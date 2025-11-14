import jwt
import datetime
from functools import wraps
from flask import request, redirect, url_for
from config import JWT_SECRET, ADMIN_USER, ADMIN_PASS


def issue_token(username):
    payload = {
        "sub":   username,
        "name":  username,
        "admin": True,
        "iat":   datetime.datetime.utcnow(),
        "exp":   datetime.datetime.utcnow() + datetime.timedelta(hours=8),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm="HS256")


def validate_token(token):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def check_credentials(username, password):
    return username == ADMIN_USER and password == ADMIN_PASS


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get("jwt")
        if not token:
            return redirect(url_for("admin_login"))
        data = validate_token(token)
        if not data or not data.get("admin"):
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated
