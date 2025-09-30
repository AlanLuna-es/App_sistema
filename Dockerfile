FROM python:3.9-slim

WORKDIR /app

COPY app_sis.py /app

COPY templates/ /app/templates

COPY static/ /app/static

COPY requirements.txt /app

RUN pip install --no-cache-dir flask

EXPOSE 5000

CMD ["python", "app_sis.py"]
