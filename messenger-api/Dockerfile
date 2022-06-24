# FROM ubuntu:20.04
FROM arm64v8/ubuntu:20.04

RUN apt update \
    && apt -y install python3 python3-pip \
    && apt -y autoclean

WORKDIR /usr/src/app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . . 

CMD [ "bash", "./bootstrap.sh" ]