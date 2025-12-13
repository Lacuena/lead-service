
FROM python:3.10-slim

WORKDIR /app

# Copia los archivos de dependencia y los instala
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
