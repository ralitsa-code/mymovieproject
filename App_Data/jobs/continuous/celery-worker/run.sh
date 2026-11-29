#!/bin/bash
set -e

cd "${APP_PATH:-/home/site/wwwroot}"

python -m celery -A mymovie worker --loglevel=info