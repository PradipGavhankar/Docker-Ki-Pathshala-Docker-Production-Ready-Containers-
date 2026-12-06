const http = require("node:http");

const port = Number.parseInt(process.env.PORT ?? "3000", 10);
if (!Number.isInteger(port) || port < 1 || port > 65_535) {
  throw new Error("PORT must be an integer between 1 and 65535");
}

const server = http.createServer((request, response) => {
  const route = new URL(request.url ?? "/", "http://localhost").pathname;
  const allowedRoute = route === "/" || route === "/healthz";
  const status =
    request.method === "GET" ? (allowedRoute ? 200 : 404) : 405;
  const payload =
    status === 405
      ? { error: "method not allowed" }
      : route === "/healthz" && status === 200
      ? { status: "ok" }
      : route === "/" && status === 200
        ? { service: "pathshala-node-api", status: "ready" }
        : { error: "not found" };

  response.writeHead(status, { "content-type": "application/json" });
  response.end(JSON.stringify(payload));
  console.log(
    JSON.stringify({
      method: request.method,
      route,
      status,
    }),
  );
});

server.requestTimeout = 15_000;
server.headersTimeout = 10_000;
server.keepAliveTimeout = 5_000;

server.listen(port, "0.0.0.0", () => {
  console.log(JSON.stringify({ event: "listening", port }));
});
server.on("error", (error) => {
  console.error(JSON.stringify({ event: "server-error", message: error.message }));
  process.exitCode = 1;
});

let shuttingDown = false;
function shutdown(signal) {
  if (shuttingDown) return;
  shuttingDown = true;
  console.log(JSON.stringify({ event: "shutdown", signal }));

  const forceClose = setTimeout(() => {
    server.closeAllConnections();
    process.exitCode = 1;
  }, 10_000);
  forceClose.unref();

  server.close((error) => {
    clearTimeout(forceClose);
    if (error) {
      console.error(JSON.stringify({ event: "shutdown-error", message: error.message }));
      process.exitCode = 1;
    }
  });
}

process.once("SIGTERM", () => shutdown("SIGTERM"));
process.once("SIGINT", () => shutdown("SIGINT"));
