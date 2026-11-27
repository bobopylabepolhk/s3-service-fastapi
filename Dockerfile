FROM python:3.10.4

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY ./application /code/application
COPY ./scripts /code/scripts
 
CMD chmod +x ./scripts/start-dev.sh && ./scripts/start-dev.sh
