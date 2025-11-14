import os
from dotenv import load_dotenv

load_dotenv()

JWT_SECRET   = os.getenv("JWT_SECRET", "supersecretkey123")
ADMIN_USER   = os.getenv("ADMIN_USER", "admin")
ADMIN_PASS   = os.getenv("ADMIN_PASS")
FLASK_ENV    = os.getenv("FLASK_ENV", "production")
UPLOAD_DIR   = os.path.join(os.path.dirname(__file__), "uploads")
