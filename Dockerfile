FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    xvfb \
    xauth \
    libx11-6 \
    libxrandr2 \
    libxtst6 \
    libxi6 \
    libxcb1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . /workspace

CMD ["python", "run_agent.py", "--task", "Open Firefox and search for CS663"]
