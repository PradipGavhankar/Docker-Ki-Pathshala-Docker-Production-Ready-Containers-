# syntax=docker/dockerfile:1

# CI should supply an approved, immutable Node base-image digest for releases.
ARG NODE_BASE=node:24-alpine

# No package install is needed: the service uses only Node's built-in modules.
FROM ${NODE_BASE}

# Set production defaults without embedding credentials or environment secrets.
ENV NODE_ENV=production \
    PORT=3000

# Use a stable working directory for the application.
WORKDIR /app

# Copy only the entrypoint and keep it owned/readable by the built-in node user.
COPY --chown=node:node --chmod=0444 server.js ./server.js

# Run as the non-root identity already provided by the official Node image.
USER node

# Document the application listener; choose host exposure at runtime.
EXPOSE 3000

# Probe with Node's built-in fetch so no extra diagnostic package is installed.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD ["node", "-e", "fetch('http://127.0.0.1:3000/healthz').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"]

# Make the intended shutdown signal explicit and keep Node as PID 1.
STOPSIGNAL SIGTERM
CMD ["node", "server.js"]
