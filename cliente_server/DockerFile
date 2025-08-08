# microservicio/Dockerfile
FROM python:3.10-slim

RUN apt-get update && \
    apt-get install -y ffmpeg libsm6 libxext6 && \
    apt-get clean

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir flask flasgger opencv-python moviepy

EXPOSE 5000
CMD ["python", "app.py"]
