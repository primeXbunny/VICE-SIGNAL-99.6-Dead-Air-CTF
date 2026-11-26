FROM python:3.12-slim

RUN useradd -m -u 1000 station

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ templates/
COPY static/ static/
COPY flag.txt challenge/flag.txt

RUN chown -R station:station /app
USER station

EXPOSE 5000

CMD ["python", "app.py"]
