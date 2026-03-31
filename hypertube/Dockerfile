FROM ubuntu:22.04

RUN apt-get update && apt-get install -y curl && \
    curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && \
    apt-get install -y nodejs

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install

COPY src/client/package.json src/client/package-lock.json* ./src/client/
RUN cd src/client && npm install

RUN apt-get update && apt-get install -y ffmpeg wget && \
    wget https://download.tsi.telecom-paristech.fr/gpac/new_builds/linux64/gpac/gpac_26.03-DEV-rev106-gf82ddd3c-master_amd64.deb && \
    apt-get install -y ./gpac_26.03-DEV-rev106-gf82ddd3c-master_amd64.deb && \
    rm gpac_26.03-DEV-rev106-gf82ddd3c-master_amd64.deb && \
    rm -rf /var/lib/apt/lists/*

COPY . .



RUN npm run build

EXPOSE 8080

CMD ["npm", "run", "dev-srv"]