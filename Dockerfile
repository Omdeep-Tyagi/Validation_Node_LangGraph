# 1️⃣ Base image
FROM python:3.11-slim

# 2️⃣ Environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# 3️⃣ Set working directory
WORKDIR /app

# 4️⃣ Install system dependencies (minimal)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 5️⃣ Copy dependency files first (for Docker cache)
COPY requirements.txt .

# 6️⃣ Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7️⃣ Copy application code
COPY api ./api
COPY core ./core
COPY plugins ./plugins

# 8️⃣ Expose port
EXPOSE 8000

# 9️⃣ Run the API
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
