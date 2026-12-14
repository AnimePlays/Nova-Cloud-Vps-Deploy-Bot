#!/usr/bin/env python3
import os, sys, time
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

PVE_HOST = os.getenv("PVE_HOST", "192.168.1.100")
PVE_PORT = os.getenv("PVE_PORT", "8006")
PVE_NODE = os.getenv("PVE_NODE", "pve")
PVE_USER = os.getenv("PVE_USER", "root@pam")
PVE_PASSWORD = os.getenv("PVE_PASSWORD", "")
VERIFY_SSL = os.getenv("PVE_VERIFY_SSL", "false").lower() == "true"

BASE_URL = f"https://{PVE_HOST}:{PVE_PORT}/api2/json"
SESSION = requests.Session()
SESSION.verify = VERIFY_SSL
CSRF_TOKEN = None
TICKET = None


def login():
    """Get ticket + CSRF token from Proxmox"""
    global CSRF_TOKEN, TICKET
    resp = SESSION.post(
        f"{BASE_URL}/access/ticket",
        data={"username": PVE_USER, "password": PVE_PASSWORD},
        timeout=30,
    )
    if resp.status_code >= 400:
        raise RuntimeError(f"Login failed {resp.status_code}: {resp.text}")
    data = resp.json()["data"]
    TICKET = data["ticket"]
    CSRF_TOKEN = data["CSRFPreventionToken"]
    SESSION.cookies.set("PVEAuthCookie", TICKET)


def api_request(method, path, data=None):
    if not TICKET:
        login()
    headers = {"CSRFPreventionToken": CSRF_TOKEN}
    resp = SESSION.request(method, f"{BASE_URL}{path}", json=data, headers=headers, timeout=30)
    if resp.status_code >= 400:
        raise RuntimeError(f"API error {resp.status_code}: {resp.text}")
    return resp.json().get("data")


# --- rest of the file (get_next_vmid, wait_for_task, create_kvm, create_lxc) stays the same ---