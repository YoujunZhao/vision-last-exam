FROM python:3.11-slim AS runtime
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir numpy pillow scipy opencv-python-headless

FROM runtime AS prepare
WORKDIR /build
COPY assets/ /build/
RUN python prepare.py /clips

FROM runtime
WORKDIR /workspace
COPY --from=prepare /clips/ /workspace/
CMD ["sleep", "infinity"]
