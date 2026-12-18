FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends mysql-server-core-8.0 python3-venv ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN python3 -m venv /opt/env && /opt/env/bin/pip install --no-cache-dir -r requirements.txt
COPY main.py core.py schema.sql start.py ./
USER 1000
CMD ["/opt/env/bin/python","start.py"]
