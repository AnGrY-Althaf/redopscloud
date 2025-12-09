import os
import random
from datetime import datetime

REGIONS = [
    {"code": "nyc3", "label": "US-EAST-1 (New York)"},
    {"code": "sfo3", "label": "US-WEST-1 (San Francisco)"},
    {"code": "ams3", "label": "EU-WEST-1 (Amsterdam)"},
    {"code": "sgp1", "label": "AP-SOUTH-1 (Singapore)"},
]

SIZES = {
    "s-1vcpu-1gb":  {"cpu": "1 vCPU", "ram": "1 GB RAM", "disk": "25 GB", "price": "$6/mo"},
    "s-2vcpu-4gb":  {"cpu": "2 vCPU", "ram": "4 GB RAM", "disk": "80 GB", "price": "$24/mo"},
    "s-4vcpu-8gb":  {"cpu": "4 vCPU", "ram": "8 GB RAM", "disk": "160 GB", "price": "$48/mo"},
    "s-8vcpu-16gb": {"cpu": "8 vCPU", "ram": "16 GB RAM", "disk": "320 GB", "price": "$96/mo"},
}

# In-memory instance store (replace with DB in production)
INSTANCES = []


def create_instance(name, region, size, os_name):
    chosen = SIZES.get(size, SIZES["s-1vcpu-1gb"])
    instance = {
        "id":         f"roc-{os.urandom(4).hex()}",
        "name":       name,
        "status":     "active",
        "region":     next((r["label"] for r in REGIONS if r["code"] == region), region),
        "region_code": region,
        "spec":       f"{size} · {chosen['cpu']} · {chosen['ram']} · {chosen['disk']} SSD",
        "ip":         f"45.33.{random.randint(1,254)}.{random.randint(1,254)}",
        "private_ip": f"10.0.2.{len(INSTANCES) + 10}",
        "os":         os_name,
        "created":    datetime.utcnow().strftime("%b %d, %Y"),
        "monthly":    chosen["price"],
        "backups":    False,
    }
    INSTANCES.append(instance)
    return instance
