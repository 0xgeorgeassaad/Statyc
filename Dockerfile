FROM ubuntu:24.04

# Prevent apt from prompting for timezone etc.
# ENV DEBIAN_FRONTEND=noninteractive

# Install base dependencies:
# - python3, pip for Python
# - curl for downloading uv and webi
# - ca-certificates for HTTPS
# - bash (already in ubuntu but explicit is good)
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    curl \
    ca-certificates \
    bash \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

# Install Go via webi
# webi installs to ~/.local, so we set HOME explicitly and add to PATH
ENV HOME=/root
RUN curl -sS https://webi.sh/golang | sh

# webi puts Go binaries here
ENV PATH="$HOME/.local/opt/go/bin:$HOME/.local/bin:$PATH"

RUN go install github.com/bootdotdev/bootdev@latest

WORKDIR /app

# Cache dependencies first
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

# Copy the rest of the project
# COPY . . # instead use a bind mount

ENTRYPOINT []

#CMD ["bash", "main.sh"]
CMD ["echo", "use -it mode"]
