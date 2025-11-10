# Red-Ops Cloud — Platform Backend

Internal cloud management platform. Provides compute instance provisioning, AI support chatbot, and admin control plane.

## Stack

- Python 3.10 / Flask
- JWT authentication (HS256)
- Nginx reverse proxy
- Supervised process management

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## Environment

Copy `.env.example` to `.env` and fill in values before running.

## Deployment

See `deploy/` for Docker and nginx configs.
