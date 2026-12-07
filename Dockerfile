
FROM python:3.12-slim

# Python configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Create a non-root application user
RUN useradd --create-home --uid 10001 appuser

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source files
COPY --chown=appuser:appuser api.py .
COPY --chown=appuser:appuser code_reviewer.py .
COPY --chown=appuser:appuser rag.py .
COPY --chown=appuser:appuser review_schema.py .
COPY --chown=appuser:appuser ollama_config.py .

# Copy the coding knowledge base
COPY --chown=appuser:appuser knowledge_base ./knowledge_base

# Create persistent database directory
RUN mkdir -p /app/chroma_db \
    && chown -R appuser:appuser /app

# Run as a non-root user
USER appuser

EXPOSE 8000

# Start FastAPI
CMD ["uvicorn", "api:app", "--host", "127.0.0.1", "--port", "8000"]
