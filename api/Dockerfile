FROM python:3.12-slim

WORKDIR /app

COPY src/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/

ENV PYTHONPATH=/app/src
ENV API_INTERNAL_PORT=5000

EXPOSE 5000

CMD ["python", "src/app.py"]
