"""Minimal Python + Node server that reports the runtime it is running in."""

import json
import os
import subprocess
import sys

from fastapi import FastAPI

app = FastAPI(title="python-node-server")


def _run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        text = (out.stdout or out.stderr).strip()
        return text.splitlines()[0] if text else ""
    except Exception as exc:  # pragma: no cover
        return "error: %s" % exc


def python_libs():
    libs = {}
    for name in ["fastapi", "uvicorn", "PIL", "requests", "bs4", "httpx", "multipart", "jinja2", "numpy"]:
        try:
            mod = __import__(name)
            libs[name] = str(getattr(mod, "__version__", "ok"))
        except Exception as exc:
            libs[name] = "missing (%s)" % exc.__class__.__name__
    return libs


def node_packages():
    script = (
        "const fs=require('fs');"
        "const v=p=>JSON.parse(fs.readFileSync('/app/node_modules/'+p+'/package.json','utf8')).version;"
        "console.log(JSON.stringify({express:v('express'),sharp:v('sharp')}))"
    )
    raw = _run(["node", "-e", script])
    try:
        return json.loads(raw)
    except Exception:
        return {"error": raw}


@app.get("/")
def root():
    return {
        "service": "python-node-server",
        "status": "running",
        "python": sys.version.split()[0],
        "node": _run(["node", "-v"]),
        "endpoints": ["/", "/health", "/versions"],
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/versions")
def versions():
    return {
        "python": sys.version.split()[0],
        "python3_v": _run(["python3", "-V"]),
        "node": _run(["node", "-v"]),
        "npm": _run(["npm", "-v"]),
        "machine": "%s %s" % (os.uname().sysname, os.uname().machine),
        "python_libs": python_libs(),
        "node_packages": node_packages(),
    }
