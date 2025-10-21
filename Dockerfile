# Use a lightweight base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (optional but good for PDFs)
RUN apt-get update && apt-get install -y \
    build-essential \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Ensure Python can find the app package
ENV PYTHONPATH=/app

# Expose the port FastAPI will run on
EXPOSE 8080

# Start FastAPI with Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]