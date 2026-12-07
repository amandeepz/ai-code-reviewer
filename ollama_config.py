
import os
import ollama


# Read Ollama server address from environment.
# Default: Ollama running locally on Windows.

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://127.0.0.1:11434"
)


# Create a shared Ollama client.

client = ollama.Client(
    host=OLLAMA_HOST
)
