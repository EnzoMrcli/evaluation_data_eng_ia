FROM python:3.10-slim

WORKDIR /app

# dependencies système pour opencv
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libglib2.0-0 \
    libsm6 \
    libxrender1 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src
COPY data/ ./data
RUN mkdir -p /app/output

ENV PYTHONPATH=/app/src

ENTRYPOINT ["python", "-m", "main"]
