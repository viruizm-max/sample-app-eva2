FROM python:3.8-slim

WORKDIR /app

COPY app.py .

EXPOSE 9999

CMD ["python3", "app.py"]
