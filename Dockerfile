FROM python:3.12-slim

WORKDIR /app

# Copy dependencies first (to use Docker cache efficiently)
COPY requirements.txt .

# Upgrade pip and install dependencies cleanly
RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
