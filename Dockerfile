FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

# Copy config
COPY config.example.yaml config.yaml

# Expose port
EXPOSE 8080

# Run
CMD ["devhook"]
