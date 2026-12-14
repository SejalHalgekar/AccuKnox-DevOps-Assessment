
FROM ubuntu:24.04

LABEL maintainer="Sejal Halgekar"
LABEL description="Wisecow application container"

RUN apt-get update && apt-get install -y \
    bash \
    netcat-openbsd \
    fortune-mod \
    cowsay \
    && rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

WORKDIR /app

COPY wisecow.sh /app/wisecow.sh

RUN chmod +x /app/wisecow.sh

EXPOSE 4499

CMD ["/bin/bash", "/app/wisecow.sh"]
