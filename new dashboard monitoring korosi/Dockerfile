# Menggunakan base image Python 3.10 slim
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install dependensi sistem yang diperlukan untuk library image dan AI
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements.txt dan install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua file proyek ke folder /app di container
COPY . .

# Flask secara default menggunakan port 5000
EXPOSE 5000

# Menjalankan aplikasi menggunakan Gunicorn (lebih stabil untuk produksi)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
