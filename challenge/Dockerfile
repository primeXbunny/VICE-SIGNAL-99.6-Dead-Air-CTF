FROM python:3.12-slim

RUN useradd -m -u 1000 station

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ templates/
COPY static/ static/

# The flag comes from the CTF_FLAG build arg (set via .env / docker-compose),
# not from a plaintext file in the build context. This means there is no
# flag.txt sitting in the challenge folder itself -- it only exists inside
# the built image, reachable only by exploiting the SSTI.
ARG CTF_FLAG
RUN mkdir -p challenge && echo "$CTF_FLAG" > challenge/flag.txt

RUN chown -R station:station /app
USER station

EXPOSE 5000

CMD ["python", "app.py"]
