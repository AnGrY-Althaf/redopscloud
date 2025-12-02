import os
from flask import (
    Flask, render_template, request, redirect,
    url_for, make_response, send_from_directory
)
from auth import issue_token, token_required, check_credentials
from config import UPLOAD_DIR

app = Flask(__name__)
os.makedirs(UPLOAD_DIR, exist_ok=True)


# ── Public routes ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():
    reply = None
    if request.method == "POST":
        msg = request.form.get("message", "")
        reply = chatbot_respond(msg)
    return render_template("chatbot.html", reply=reply)


def chatbot_respond(msg):
    msg = msg.lower().strip()
    responses = {
        "hello":    "Hello! I'm the Red-Ops Cloud support assistant.",
        "help":     "I can assist with instance management, billing, and technical issues.",
        "billing":  "Please visit the billing portal or contact support@redopscloud.local.",
        "status":   "All systems operational.",
        "refund":   "Refund requests are processed within 5-7 business days.",
        "instance": "You can manage instances from the admin control plane.",
    }
    for keyword, response in responses.items():
        if keyword in msg:
            return response
    return "I didn't quite understand that. Could you rephrase?"


# ── Uploads (static serving) ───────────────────────────────────────────────────

@app.route("/uploads/<path:filename>")
def serve_upload(filename):
    return send_from_directory(UPLOAD_DIR, filename)


# ── Admin routes ───────────────────────────────────────────────────────────────

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if check_credentials(username, password):
            token = issue_token(username)
            resp = make_response(redirect(url_for("admin_dashboard")))
            resp.set_cookie("jwt", token, httponly=True)
            return resp
        error = "Invalid credentials."
    return render_template("admin_login.html", error=error)


@app.route("/admin")
@token_required
def admin_dashboard():
    return render_template("admin_dashboard.html")


@app.route("/admin/instances")
@token_required
def admin_instances():
    return render_template("admin_instances.html")


@app.route("/admin/upload", methods=["GET", "POST"])
@token_required
def admin_upload():
    message = None
    uploaded_file = None
    if request.method == "POST":
        f = request.files.get("plugin")
        if f and f.filename:
            dest = os.path.join(UPLOAD_DIR, f.filename)
            f.save(dest)
            uploaded_file = f.filename
            message = f"Plugin '{f.filename}' deployed successfully."
        else:
            message = "No file selected."
    return render_template("admin_upload.html", message=message, uploaded_file=uploaded_file)


@app.route("/admin/train", methods=["GET", "POST"])
@token_required
def admin_train():
    output = None
    if request.method == "POST":
        template = request.form.get("response_template", "")
        from jinja2 import Environment
        env = Environment()
        output = env.from_string(template).render()
    return render_template("admin_train.html", output=output)


@app.route("/admin/logout")
def admin_logout():
    resp = make_response(redirect(url_for("admin_login")))
    resp.delete_cookie("jwt")
    return resp


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
