# Use Python 3.10
FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all files
COPY . .

# Expose the HF port
EXPOSE 7860

# Run with Gunicorn (production server)
# Binding to 0.0.0.0:7860 is mandatory for HF Spaces
CMD ["gunicorn", "--bind", "0.0.0.0:7860", "app:app"]