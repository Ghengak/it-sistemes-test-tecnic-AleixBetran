FROM ubuntu:22.04

RUN apt update && apt install -y make && apt install -y python3 && apt install -y vim

WORKDIR /app

COPY . .


