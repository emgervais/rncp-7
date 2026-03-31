FROM debian:latest

RUN apt-get update && apt-get install -y \
    tshark \
    python3 \
    python3-pip && \
    rm -rf /var/lib/apt/lists/*

RUN echo "wireshark-common wireshark-common/install-setuid boolean true" | debconf-set-selections

WORKDIR /app

COPY script.py /app/script.py
COPY level02.pcap /app/level02.pcap
ENTRYPOINT ["python3", "script.py"]
