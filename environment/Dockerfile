FROM python:3.11-slim-bookworm@sha256:8868a8ce46300fe1038a2a9eb3ff740db8866b0cb30bf124379f2d3605d037ab

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
