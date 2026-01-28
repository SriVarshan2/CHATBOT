# client/Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY gui_client.py ./
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "gui_client.py"]

