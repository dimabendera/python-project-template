# якщо GPU
#FROM nvcr.io/nvidia/pytorch:22.12-py3
# якщо CPU
FROM python:3.12-slim

ENV TZ=Europe/Kiev
ENV DEBIAN_FRONTEND noninteractive

RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

WORKDIR /app
ADD requirements.txt requirements.txt

