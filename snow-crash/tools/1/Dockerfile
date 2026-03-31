FROM ubuntu:latest

RUN apt-get update && \
    apt-get install -y \
    build-essential \
    git \
    libssl-dev

RUN git clone https://github.com/openwall/john.git /opt/john

WORKDIR /opt/john/src

RUN ./configure && make -s clean && make -sj4

WORKDIR /opt/john/run

COPY ./a /opt/john/run/a

ENTRYPOINT ["sh", "-c", "./john /opt/john/run/a"]

