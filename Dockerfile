# syntax=docker/dockerfile:1.4
FROM mcr.microsoft.com/playwright/python:v1.49.0-jammy

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt requirements-dev.txt ./
RUN --mount=type=cache,target=/root/.cache/pip pip install --upgrade -r requirements-dev.txt

COPY . .

ENTRYPOINT ["pytest"]
