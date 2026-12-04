FROM python:3.12-slim

RUN useradd -m -u 1000 station

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ templates/
COPY static/ static/
COPY tapes/ tapes/

# The real flag comes from the CTF_FLAG build arg (set via .env / docker-compose)
# and is sealed into the OPERATOR VAULT at a non-obvious path -- never in the web
# root, never in the public tapes/ directory. There is no flag file in the
# source tree; it only exists inside the built image. The ten flag-shaped DECOY
# files at the "obvious" locations are planted by the app at startup, so an
# attacker who path-traverses to flag.txt / challenge/flag.txt / etc. only ever
# reads a dud. The real path can only be learned by reading app.py through the
# archive file-read bug (see the MASTER_ARCHIVE constant) and then reading it.
ARG CTF_FLAG
RUN mkdir -p vault/8f21c9d4 && echo "$CTF_FLAG" > vault/8f21c9d4/tx0996_master.tape

RUN chown -R station:station /app
USER station

EXPOSE 5000

CMD ["python", "app.py"]
