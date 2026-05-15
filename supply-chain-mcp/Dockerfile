FROM python:3.12-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uv/bin-dir/
ENV PATH="/uv/bin-dir:${PATH}"

# Copy project files
COPY pyproject.toml ./
COPY app ./app

# Install dependencies
RUN uv sync --no-dev

# Expose port
EXPOSE 8080

# Run the server
CMD ["uv", "run", "python", "app/mcp_server.py"]
