FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server ./server
COPY client ./client

ENV MUWEB_HOST=0.0.0.0
ENV MUWEB_PORT=8080
ENV MUWEB_DB_PATH=/app/data/mu_web.db

RUN mkdir -p /app/data
EXPOSE 8080

CMD ["python", "server/main.py"]
