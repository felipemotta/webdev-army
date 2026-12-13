FROM mcr.microsoft.com/devcontainers/javascript-node:1-22-bookworm
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv chromium ca-certificates git && rm -rf /var/lib/apt/lists/*
USER node
ENV NPM_CONFIG_PREFIX=/home/node/.npm-global
ENV PATH=/home/node/.npm-global/bin:$PATH
RUN mkdir -p /home/node/.npm-global
