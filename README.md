# \# AI Code Reviewer

# 

# \[!\[AI Code Reviewer CI](https://github.com/amandeepz/ai-code-reviewer/actions/workflows/ci.yml/badge.svg)](https://github.com/amandeepz/ai-code-reviewer/actions/workflows/ci.yml)

# !\[Python](https://img.shields.io/badge/Python-3.12-blue)

# !\[FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688)

# !\[Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)

# !\[AI](https://img.shields.io/badge/AI-LLM%20%7C%20RAG-purple)

# 

# An AI-powered code review application that combines deterministic rule-based analysis with Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG) to identify potential code issues and generate actionable improvement recommendations.

# 

# The application uses locally hosted LLMs through Ollama, semantic search with ChromaDB, structured outputs with Pydantic, and a FastAPI backend.

# 

# \## Overview

# 

# Traditional code-review tools often rely on predefined rules and static analysis. This project extends that approach by combining deterministic checks with context-aware AI analysis.

# 

# The system retrieves relevant software engineering guidelines from a knowledge base, supplies the retrieved context to an LLM, and generates structured code-review findings.

# 

# The application is accessible through both a command-line interface (CLI) and REST API.

# 

# \## Key Features

# 

# \- \*\*Hybrid Code Analysis:\*\* Combines deterministic rule-based checks with LLM-powered code review.

# \- \*\*LLM Integration:\*\* Uses locally hosted Llama 3 through Ollama for code analysis and recommendations.

# \- \*\*Retrieval-Augmented Generation (RAG):\*\* Retrieves relevant coding guidelines before generating review results.

# \- \*\*Semantic Search:\*\* Uses EmbeddingGemma embeddings and ChromaDB for similarity-based document retrieval.

# \- \*\*Structured LLM Outputs:\*\* Uses JSON Schema to constrain model responses to a predefined structure.

# \- \*\*Data Validation:\*\* Uses Pydantic to validate generated responses before processing them.

# \- \*\*REST API:\*\* Exposes code-review functionality through FastAPI endpoints.

# \- \*\*Automated Testing:\*\* Uses Pytest to validate rule-based analysis, API behavior, document processing, and response schemas.

# \- \*\*Containerization:\*\* Packages the backend application using Docker.

# \- \*\*Continuous Integration:\*\* Uses GitHub Actions to automate compilation, testing, evaluation, and Docker image builds.

# 

# \## Architecture

# 

# ```mermaid

# flowchart TD

# &#x20;   A\[Source Code Input] --> B\[CLI / FastAPI]

# &#x20;   B --> C\[Rule-Based Analysis]

# &#x20;   B --> D\[RAG Pipeline]

# 

# &#x20;   D --> E\[EmbeddingGemma]

# &#x20;   E --> F\[ChromaDB Vector Search]

# &#x20;   F --> G\[Retrieved Coding Guidelines]

# 

# &#x20;   G --> H\[Prompt Construction]

# &#x20;   A --> H

# &#x20;   H --> I\[Llama 3 via Ollama]

# 

# &#x20;   I --> J\[JSON Schema Constrained Output]

# &#x20;   J --> K\[Pydantic Validation]

# 

# &#x20;   C --> L\[Final Code Review Report]

# &#x20;   K --> L

# 

# &#x20;   L --> M\[CLI Output / REST API Response]

# ```

# 

# \## Technology Stack

# 

# | Category | Technologies |

# |---|---|

# | Programming Language | Python 3.12 |

# | LLM | Llama 3 |

# | LLM Runtime | Ollama |

# | Embedding Model | EmbeddingGemma |

# | Vector Database | ChromaDB |

# | AI Architecture | Retrieval-Augmented Generation (RAG) |

# | Structured Output | JSON Schema, Pydantic |

# | Backend Framework | FastAPI |

# | API Server | Uvicorn |

# | Testing | Pytest |

# | Containerization | Docker, Docker Compose |

# | CI | GitHub Actions |

# 

# \## RAG Pipeline

# 

# The application uses RAG to provide relevant coding guidelines as additional context during code review.

# 

# The pipeline consists of the following stages:

# 

# 1\. \*\*Knowledge Base:\*\* Software engineering and coding guidelines are maintained in Markdown documents.

# 2\. \*\*Document Chunking:\*\* Documents are divided into smaller chunks for retrieval.

# 3\. \*\*Embedding Generation:\*\* EmbeddingGemma converts document chunks into numerical vector representations.

# 4\. \*\*Vector Storage:\*\* ChromaDB stores embeddings and associated document information.

# 5\. \*\*Semantic Retrieval:\*\* The submitted source code is used to construct a retrieval query, and relevant guideline chunks are retrieved.

# 6\. \*\*Context-Aware Generation:\*\* Retrieved guidelines are included in the LLM prompt.

# 7\. \*\*Structured Response:\*\* Llama 3 generates a code-review response following the supplied JSON Schema.

# 8\. \*\*Validation:\*\* Pydantic validates the generated response before it is formatted into the final report.

# 

# \## Code Review Process

# 

# The application uses two complementary analysis approaches.

# 

# \### 1. Deterministic Rule-Based Analysis

# 

# Predefined Python checks identify specific code patterns, including:

# 

# \- Potential division-by-zero scenarios involving simple zero-initialized variables.

# \- Missing standard I/O headers when `printf` is used.

# 

# \### 2. LLM-Based Analysis

# 

# Llama 3 reviews the submitted code using retrieved coding guidelines and generates findings covering:

# 

# \- Logical errors

# \- Security vulnerabilities

# \- Performance concerns

# \- Error-handling problems

# \- Edge cases

# \- Maintainability

# 

# Both result sources are displayed separately in the final report.

# 

# \## REST API

# 

# The application exposes the following endpoints:

# 

# | Method | Endpoint | Description |

# |---|---|---|

# | GET | `/health` | Checks API availability |

# | POST | `/review` | Submits source code for review |

# 

# \### Example Request

# 

# ```http

# POST /review

# Content-Type: application/json

# ```

# 

# Request body:

# 

# ```json

# {

# &#x20; "code": "#include <stdio.h>\\nint main() { int a = 10; int b = 0; printf(\\"%d\\", a / b); return 0; }"

# }

# ```

# 

# \### Example Response

# 

# ```json

# {

# &#x20; "report": "CODE REVIEW REPORT\\n\\nSUMMARY:\\n1 issue found\\n\\nLLM-IDENTIFIED ISSUES:\\n..."

# }

# ```

# 

# The report contains the summary, LLM-identified findings, and deterministic rule-based findings.

# 

# Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

# 

# \## Getting Started

# 

# \### Prerequisites

# 

# \- Python 3.12

# \- Ollama

# \- Docker Desktop (for containerized execution)

# \- Git

# 

# \### 1. Clone the Repository

# 

# ```bash

# git clone https://github.com/amandeepz/ai-code-reviewer.git

# cd ai-code-reviewer

# ```

# 

# \### 2. Create a Virtual Environment

# 

# On Windows:

# 

# ```powershell

# py -3.12 -m venv .venv

# ```

# 

# \### 3. Install Dependencies

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt

# ```

# 

# \### 4. Download Required Ollama Models

# 

# ```bash

# ollama pull llama3

# ollama pull embeddinggemma

# ```

# 

# Ensure the Ollama service is running before using the application.

# 

# \### 5. Configure Ollama Connection

# 

# The application uses a shared Ollama client configured through the `OLLAMA\_HOST` environment variable.

# 

# The default local endpoint is:

# 

# ```text

# http://127.0.0.1:11434

# ```

# 

# \### 6. Index the Knowledge Base

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe -c "from rag import index\_guidelines; index\_guidelines()"

# ```

# 

# This generates embeddings and indexes the coding guidelines into ChromaDB.

# 

# \### 7. Run the CLI Application

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe code\_reviewer.py

# ```

# 

# Paste source code into the terminal and enter `END` on a new line to finish submitting it.

# 

# \### 8. Run the REST API

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000

# ```

# 

# Access the API documentation:

# 

# ```text

# http://127.0.0.1:8000/docs

# ```

# 

# \## Docker Deployment

# 

# The backend application can be containerized using Docker and Docker Compose.

# 

# Ollama and its models remain hosted on the Windows machine, while the Python backend and ChromaDB storage run within the Docker environment.

# 

# \### Prerequisites

# 

# \- Docker Desktop installed and running.

# \- Docker Desktop host networking enabled.

# \- Ollama running on the host with the required models downloaded.

# 

# \### Build and Run

# 

# From the project root directory:

# 

# ```bash

# docker compose up --build

# ```

# 

# The container:

# 

# 1\. Installs Python dependencies.

# 2\. Initializes and indexes the coding guidelines.

# 3\. Starts the FastAPI application.

# 4\. Connects to Ollama using the configured host address.

# 

# \### Access the Application

# 

# Health check:

# 

# ```text

# http://127.0.0.1:8000/health

# ```

# 

# Swagger documentation:

# 

# ```text

# http://127.0.0.1:8000/docs

# ```

# 

# \### Stop the Container

# 

# ```bash

# docker compose down

# ```

# 

# The ChromaDB named volume persists across normal container restarts and container recreation.

# 

# To remove the container and its associated persistent volume:

# 

# ```bash

# docker compose down -v

# ```

# 

# \*\*Note:\*\* The Docker Compose configuration uses Docker Desktop host networking for local development. The current networking setup is intended for local development, not direct production deployment.

# 

# \## Automated Testing

# 

# The project uses Pytest for automated testing.

# 

# The test suite covers:

# 

# \- Division-by-zero detection.

# \- Normal division scenarios.

# \- Missing standard I/O header detection.

# \- Valid header handling.

# \- Pydantic schema validation.

# \- Invalid severity rejection.

# \- Empty issue-list handling.

# \- Document chunking.

# \- API health checks.

# \- Successful API request handling using mocked analysis.

# \- Request validation.

# \- API error handling.

# 

# Run the test suite:

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe -m pytest -v

# ```

# 

# \### Rule-Based Evaluation

# 

# A separate evaluation dataset is used to assess the deterministic rule engine against predefined expected findings.

# 

# Run:

# 

# ```powershell

# .\\.venv\\Scripts\\python.exe evaluate\_rules.py

# ```

# 

# The evaluation script reports:

# 

# \- True Positives

# \- False Positives

# \- False Negatives

# \- True Negatives

# \- Precision

# \- Recall

# \- Accuracy

# 

# The current evaluation dataset contains five manually curated examples and is intended as an initial functional benchmark, not a measure of production accuracy or LLM quality.

# 

# \## Continuous Integration

# 

# GitHub Actions automates the project's validation workflow on pushes and pull requests targeting the configured branches.

# 

# The CI workflow performs:

# 

# 1\. Repository checkout.

# 2\. Python environment setup.

# 3\. Dependency installation.

# 4\. Python module compilation.

# 5\. Pytest execution.

# 6\. Rule-based evaluation.

# 7\. Docker image build.

# 

# Workflow configuration:

# 

# ```text

# .github/workflows/ci.yml

# ```

# 

# \[View GitHub Actions Workflows](https://github.com/amandeepz/ai-code-reviewer/actions)

# 

# \## Project Structure

# 

# ```text

# ai-code-reviewer/

# │

# ├── .github/

# │   └── workflows/

# │       └── ci.yml

# │

# ├── knowledge\_base/

# │   └── coding\_guidelines.md

# │

# ├── tests/

# │   ├── test\_api.py

# │   └── test\_code\_reviewer.py

# │

# ├── api.py

# ├── code\_reviewer.py

# ├── rag.py

# ├── review\_schema.py

# ├── ollama\_config.py

# │

# ├── evaluate\_rules.py

# ├── evaluation\_dataset.json

# ├── test\_embeddings.py

# │

# ├── requirements.txt

# ├── Dockerfile

# ├── compose.yaml

# ├── .dockerignore

# └── .gitignore

# ```

# 

# \## Future Improvements

# 

# \- Expand static analysis using language-aware parsing and more comprehensive checks.

# \- Improve retrieval relevance using similarity thresholds and retrieval evaluation.

# \- Develop a larger LLM evaluation dataset.

# \- Introduce code-quality scoring and severity-based prioritization.

# \- Add support for multiple programming languages.

# \- Integrate additional automated analysis tools.

# \- Explore agent-based workflows and tool calling.

# \- Extend CI/CD with automated deployment.

# 

# \## Author

# 

# \*\*Amandeep Singh\*\*

# 

# GitHub: \[@amandeepz](https://github.com/amandeepz)

# 

# Project Repository: \[AI Code Reviewer](https://github.com/amandeepz/ai-code-reviewer)



