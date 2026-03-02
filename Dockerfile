FROM python:3.14-alpine3.23
LABEL maintainer="elagoht"

ENV PYTHONUNBUFFERED=1

COPY ./requirements.txt /tmp/requirements.txt
COPY ./app /app

WORKDIR /app

EXPOSE 8000

RUN python -m venv /.venv && \
  /.venv/bin/pip install --upgrade pip && \
  /.venv/bin/pip install -r /tmp/requirements.txt && \
  rm -rf /tmp && \
  adduser --disabled-password --no-create-home django

ENV PATH="/.venv/bin:$PATH"

USER django

