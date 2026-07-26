FROM python:3.11-slim

# Prevent Python from writing .pyc files and force stdout/stderr flushing
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install Python dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Flask app port
EXPOSE 5000

# If your main file is different (e.g., app.py/main.py), update below.
# Prefer gunicorn for production-style runs
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
