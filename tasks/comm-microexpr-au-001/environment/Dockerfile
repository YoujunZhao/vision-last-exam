FROM python:3.12-slim
RUN python -m pip install --no-cache-dir --only-binary=:all: numpy pillow scipy opencv-python-headless
WORKDIR /workspace
COPY assets/ /workspace/
CMD ["sleep", "infinity"]
