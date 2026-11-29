
#!/bin/bash
set -e

VIRTUALENVIRONMENT_PATH=$(find /tmp -type d -name antenv -print -quit 2>/dev/null)

if [ -z "$VIRTUALENVIRONMENT_PATH" ]; then
    echo "ERROR: Python virtual environment antenv was not found."
    exit 1
fi

APP_DIR=$(dirname "$VIRTUALENVIRONMENT_PATH")

source "$VIRTUALENVIRONMENT_PATH/bin/activate"

cd "$APP_DIR"

echo "Python: $(which python)"
echo "Application directory: $APP_DIR"

python -m celery -A mymovie worker --loglevel=info
