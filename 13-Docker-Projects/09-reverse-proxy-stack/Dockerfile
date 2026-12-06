# syntax=docker/dockerfile:1

# CI should replace this mutable tag with a reviewed Nginx image digest.
ARG NGINX_BASE=nginxinc/nginx-unprivileged:stable-alpine

# Use Nginx's unprivileged image and its non-root listener on port 8080.
FROM ${NGINX_BASE}

# Add only the reviewed reverse-proxy virtual-host configuration.
COPY --chown=101:101 nginx.conf /etc/nginx/conf.d/default.conf

# Document the proxy listener; host access is explicitly loopback-only in Compose.
EXPOSE 8080

# Make the runtime identity explicit and avoid root-owned worker processes.
USER 101:101

# Allow Nginx to drain requests during a graceful stop.
STOPSIGNAL SIGQUIT
