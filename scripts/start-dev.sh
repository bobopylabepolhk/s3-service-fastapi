#!/usr/bin/env bash

set -e

DEFAULT_MODULE_NAME=application.main

MODULE_NAME=${MODULE_NAME:-$DEFAULT_MODULE_NAME}
VARIABLE_NAME=${VARIABLE_NAME:-app}
export APP_MODULE=${APP_MODULE:-"$MODULE_NAME:$VARIABLE_NAME"}

HOST=${HOST:-0.0.0.0}
PORT=${PORT:-8005}

# Start Uvicorn with live reload
exec uvicorn --reload --proxy-headers --log-level debug --host $HOST --port $PORT "$APP_MODULE"
