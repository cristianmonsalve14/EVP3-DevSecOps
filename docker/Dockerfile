FROM python:3.11-slim

WORKDIR /app

COPY ../src .

RUN pip install --upgrade pip

CMD ["python","secure_sql_injection.py"]