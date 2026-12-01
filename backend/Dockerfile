FROM python:3.10-slim

WORKDIR /backend

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python train.py

CMD uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}