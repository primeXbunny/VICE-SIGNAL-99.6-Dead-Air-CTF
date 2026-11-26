import os
from datetime import datetime

from flask import Flask, render_template, render_template_string, request, jsonify

app = Flask(__name__)

# The flag lives only in challenge/flag.txt on disk. It is never loaded into
# the app's config, globals, or template context, so it can't leak through
# any normal page -- only direct filesystem/process access reaches it.
HIDDEN_TRANSMISSION_ID = "TX-0996-GHOSTWAVE"

SCHEDULE = [
    {"time": "22:00", "slot": "Static Hours", "dj": "Ghostwave", "note": "Ambient interference loops"},
    {"time": "23:06", "slot": "Night Frequency", "dj": "Ghostwave", "note": "Listener call-ins"},
    {"time": "00:30", "slot": "Dead Air Block", "dj": "UNKNOWN", "note": "Scheduled but never aired"},
    {"time": "02:00", "slot": "Signal Drift", "dj": "Ghostwave", "note": "Archive rebroadcast"},
]

DJ_MESSAGES = []


@app.route("/")
def home():
    return render_template("index.html", schedule=SCHEDULE[:2])


@app.route("/schedule")
def schedule():
    return render_template("schedule.html", schedule=SCHEDULE)


@app.route("/dj-messages", methods=["GET", "POST"])
def dj_messages():
    if request.method == "POST":
        name = request.form.get("name", "").strip()[:60]
        message = request.form.get("message", "").strip()[:280]
        if name and message:
            DJ_MESSAGES.append({
                "name": name,
                "message": message,
                "ts": datetime.utcnow().strftime("%H:%M:%S"),
            })
    return render_template("dj_messages.html", messages=DJ_MESSAGES[-20:])


@app.route("/diagnostics")
def diagnostics():
    return render_template("diagnostics.html", tx_id=HIDDEN_TRANSMISSION_ID)


@app.route("/transmission/preview", methods=["GET", "POST"])
def transmission_preview():
    """
    Internal tool used by station engineers to preview how a caption will
    look on the on-air broadcast ticker before it is scheduled. Captions
    support a small set of formatting tags.
    """
    rendered = None
    error = None
    caption = ""

    if request.method == "POST":
        caption = request.form.get("caption", "")
        template = "{%% set tx = '%s' %%}<div class=\"ticker-line\">%s</div>" % (
            HIDDEN_TRANSMISSION_ID,
            caption,
        )
        try:
            rendered = render_template_string(template)
        except Exception as exc:
            error = str(exc)

    return render_template(
        "preview.html", rendered=rendered, error=error, caption=caption
    )


@app.route("/healthz")
def healthz():
    return jsonify(status="dead-air")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
