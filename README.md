![Screenshot of Weather Proxy](static/qbiq__Logo.jpg)

# Weather Proxy API

**Weather Proxy API** is a FastAPI-based service that acts as a proxy for public weather and geocoding providers (e.g., Open-Meteo). It provides cached weather data for cities, implements health checks, logging, and resilience mechanisms, and is fully containerized with Docker for easy deployment.

This project also includes a **CI/CD workflow**, **Helm/Kubernetes support**, Prometheus-compatible metrics, and graceful shutdown handling.

---

## Features

* **Weather Data Proxy:** Fetches current weather for a city using external weather APIs.
* **Structured Logging:** All API calls and service actions are logged with contextual information for traceability.
* **Caching Layer:** Uses Redis to minimize repeated calls to external APIs.
* **Geocoding Service:** Resolves city names to coordinates for weather lookup.
* **Health Endpoints:** Provides `/health/live` and `/health/ready` for liveness/readiness probes.
* **Observability & Logging:** Structured logs with request tracing and execution metrics.
* **Error Handling & Resilience:** Handles API failures and supports retries.
* **Dockerized:** Ready for local or cloud deployment.
* **CI/CD Pipeline:** Runs linting, tests, and Docker build automatically.
* **Helm & Kubernetes:** Basic Helm chart included for Kubernetes deployment.
* **Prometheus Metrics:** Exposes `/metrics` endpoint to track latency and request counts.
* **Graceful Shutdown:** Handles SIGTERM for zero-downtime deployments.

---

## Project Structure

```
WeatherProxyAPI/
├── app/
│   ├── main.py                  # FastAPI entry point
│   ├── api/
│   │   ├── v1/
│   │   │   └── weather.py       # Weather endpoints
│   │   └── health.py            # Health endpoints
│   ├── services/
│   │   ├── weather_service.py   # Weather logic
│   │   └── geocoding_service.py # Geocoding logic
│   ├── core/
│   │   ├── cache.py             # Redis cache client
│   │   ├── config.py            # Settings/configuration
│   │   ├── decorators.py        # Logging / retry decorators
│   │   ├── logging.py           # Logger setup
│   │   └── exception_handlers.py# Global exception handling
├── tests/                       # Unit and integration tests
├── ci/                          # CI/CD configuration (GitHub Actions / GitLab CI)
│   └── workflow.yml
├── helm/                        # Basic Helm chart for Kubernetes
│   └── weather-proxy/
├── metrics/                     # Prometheus metric definitions
├── requirements.txt             # Python dependencies
├── Dockerfile                   # Production-ready container image
├── docker-compose.yml           # Compose file with Redis and app
└── README.md                    # Project documentation
```

---

## Installation

### Locally

1. **Clone the Repository:**

```bash
git clone https://github.com/yourusername/weather-proxy-api.git
cd weather-proxy-api
```

2. **Set Up Virtual Environment:**

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

3. **Install Dependencies:**

```bash
pip install -r requirements.txt
```

---

## Running the Application Locally

### Option 1 — With Uvicorn

```bash
uvicorn app.main:app --reload
```

* Access API: [http://127.0.0.1:8000/api/v1/weather?city=London](http://127.0.0.1:8000/api/v1/weather?city=London)
* Health endpoints:

  * Liveness: `/health/live`
  * Readiness: `/health/ready`
* Metrics: `/metrics`

### Option 2 — Using Docker Compose

```bash
docker-compose up --build
```

* Starts the API and Redis together, ready for local testing.

---

## Architectural Design Decisions

* **Layered Architecture:** Separation of API, services, and core modules for maintainability.
* **Caching with Redis:** Minimizes external API calls and improves performance.
* **FastAPI:** High-performance asynchronous framework for REST APIs.
* **Decorators for Logging & Retry:** Centralized cross-cutting concerns, similar to aspect-oriented programming.
* **Health Endpoints:** Supports Kubernetes liveness/readiness probes for production deployment.
* **Testing:** Combination of unit tests for services and integration tests for endpoints.
* **CI/CD:** Automated workflow runs linters, tests, and builds Docker image.
* **Helm/K8s:** Basic Helm chart allows deployment to any Kubernetes cluster.
* **Prometheus Metrics:** `/metrics` endpoint tracks request latency, counts, and upstream status.
* **Graceful Shutdown:** Handles SIGTERM signals to allow zero-downtime deployments.

---

## CI/CD Pipeline

* **Linting:** Runs `flake8`/`black` to ensure code style and quality.
* **Testing:** Executes all unit and integration tests.
* **Docker Build:** Builds production-ready image.
* **Workflow:** Example GitHub Actions workflow located in `ci/workflow.yml`.

---

## Kubernetes Deployment

* **Helm Chart:** `helm/weather-proxy/` contains templates for Deployment, Service, and ConfigMaps.
* **Prometheus Integration:** Metrics endpoint can be scraped by Prometheus in a K8s cluster.
* **Environment Variables:** Configurable via ConfigMap or Secret in Kubernetes.

---

## Testing

Run all tests:

```bash
pytest --cov=app tests/
```

* Unit tests cover service logic
* Integration tests cover API endpoints and health checks
* Coverage is currently ~90%

---

## Improvements / Future Work


* **Public Deployment:** Deploy to Render, Railway, Fly.io, or AWS Free Tier.
* **Advanced Metrics:** Add request duration histograms and upstream error counters.
* **Enhanced Logging:** Correlation IDs for request tracing across services.
* **Support Multiple Weather Providers:** Fallbacks if primary API fails.
* **Authentication & Rate Limiting:** Secure the API and prevent abuse.
* **Complete Test Coverage:** Cover remaining edge cases in models and cache logic.



