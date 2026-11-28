FROM ghcr.io/home-assistant/base:latest

RUN apk add --no-cache python3

WORKDIR /app
COPY server.py /app/server.py
COPY www /app/www

ENV WWW_DIR=/app/www \
    DATA_DIR=/data \
    PORT=8099

CMD [ "python3", "-u", "/app/server.py" ]
