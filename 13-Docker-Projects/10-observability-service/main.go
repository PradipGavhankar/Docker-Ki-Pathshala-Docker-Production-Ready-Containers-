package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"sort"
	"sync"
	"syscall"
	"time"
)

type metricKey struct {
	route  string
	status int
}

type requestMetrics struct {
	mu     sync.Mutex
	counts map[metricKey]uint64
}

func (metrics *requestMetrics) increment(route string, status int) {
	metrics.mu.Lock()
	defer metrics.mu.Unlock()
	metrics.counts[metricKey{route: route, status: status}]++
}

func (metrics *requestMetrics) writePrometheus(w http.ResponseWriter) {
	metrics.mu.Lock()
	snapshot := make(map[metricKey]uint64, len(metrics.counts))
	for key, count := range metrics.counts {
		snapshot[key] = count
	}
	metrics.mu.Unlock()

	keys := make([]metricKey, 0, len(snapshot))
	for key := range snapshot {
		keys = append(keys, key)
	}
	sort.Slice(keys, func(i, j int) bool {
		if keys[i].route == keys[j].route {
			return keys[i].status < keys[j].status
		}
		return keys[i].route < keys[j].route
	})

	w.Header().Set("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
	_, _ = fmt.Fprintln(w, "# HELP pathshala_http_requests_total Total HTTP requests by bounded route and status.")
	_, _ = fmt.Fprintln(w, "# TYPE pathshala_http_requests_total counter")
	for _, key := range keys {
		_, _ = fmt.Fprintf(
			w,
			"pathshala_http_requests_total{route=%q,status=%q} %d\n",
			key.route,
			fmt.Sprint(key.status),
			snapshot[key],
		)
	}
}

func main() {
	if len(os.Args) == 2 && os.Args[1] == "healthcheck" {
		runHealthCheck()
		return
	}

	metrics := &requestMetrics{counts: make(map[metricKey]uint64)}
	mux := http.NewServeMux()
	mux.HandleFunc("GET /healthz", func(w http.ResponseWriter, _ *http.Request) {
		metrics.increment("/healthz", http.StatusOK)
		w.WriteHeader(http.StatusOK)
		_, _ = w.Write([]byte("ok\n"))
	})
	mux.HandleFunc("GET /metrics", metrics.writePrometheus)
	mux.Handle("/", http.HandlerFunc(func(w http.ResponseWriter, request *http.Request) {
		if request.URL.Path != "/" {
			metrics.increment("unmatched", http.StatusNotFound)
			http.NotFound(w, request)
			return
		}
		metrics.increment("/", http.StatusOK)
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]string{
			"service": "pathshala-observability-service",
			"status":  "ready",
		})
	}))

	server := &http.Server{
		Addr:              ":8080",
		Handler:           mux,
		ReadHeaderTimeout: 5 * time.Second,
		IdleTimeout:       60 * time.Second,
	}
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()
	go func() {
		<-ctx.Done()
		shutdownContext, cancel := context.WithTimeout(context.Background(), 10*time.Second)
		defer cancel()
		if err := server.Shutdown(shutdownContext); err != nil {
			slog.Error("graceful shutdown failed", "error", err)
		}
	}()

	slog.Info("starting metrics service", "address", server.Addr)
	if err := server.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
		slog.Error("HTTP server failed", "error", err)
		os.Exit(1)
	}
}

func runHealthCheck() {
	client := &http.Client{Timeout: 2 * time.Second}
	response, err := client.Get("http://127.0.0.1:8080/healthz")
	if err != nil {
		os.Exit(1)
	}
	defer response.Body.Close()
	if response.StatusCode != http.StatusOK {
		os.Exit(1)
	}
}
