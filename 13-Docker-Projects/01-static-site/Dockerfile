# syntax=docker/dockerfile:1

# Release builds should override this tag with an approved immutable digest.
# Keep the base image configurable so CI can supply a reviewed, immutable reference.
ARG NGINX_BASE=nginxinc/nginx-unprivileged:stable-alpine

# The unprivileged Nginx image serves on 8080 and avoids a root master process.
FROM ${NGINX_BASE}

# Copy only the site content and keep it readable by the image's non-root UID.
COPY --chown=101:101 site/ /usr/share/nginx/html/

# Document the container port; publishing it remains a runtime decision.
EXPOSE 8080

# Make the intended non-root identity explicit instead of relying on image defaults.
USER 101:101

# Ask Nginx to finish active requests during a graceful container stop.
STOPSIGNAL SIGQUIT
