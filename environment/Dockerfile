FROM python:3.13.5@sha256:7543301786b4c4d6785bd1e6b2b5b9f0d8f7b4c2a9e3f1d6c8b5a2e4f7d9c1b

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log