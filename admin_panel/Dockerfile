FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["sh", "-c", "uvicorn app.main:app --host ${ADMIN_PANEL_HOST:-0.0.0.0} --port ${ADMIN_PANEL_PORT:-8002}"]
