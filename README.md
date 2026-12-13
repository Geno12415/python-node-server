# python-node-server

One container with Python 3.12 and Node.js 20, plus the Python and Node libraries
listed below. Used as a small always-addressable server.

## Endpoints

- `GET /` - service summary (Python version, Node version)
- `GET /health` - `{"status":"ok"}`
- `GET /versions` - runs `python3 -V` and `node -v` inside the container and imports
  every Python library; also prints the installed Node package versions

## Pinned versions

Python 3.12.8, Node.js 20.18.1.

Python: fastapi 0.115.6, uvicorn 0.34.0, pillow 11.1.0, requests 2.32.3,
beautifulsoup4 4.12.3, httpx 0.28.1, python-multipart 0.0.20, jinja2 3.1.5, numpy 2.2.1.

Node: express 4.21.2, sharp 0.33.5.

## Local run

```bash
docker build -t python-node-server .
docker run --rm -p 8000:8000 python-node-server
curl http://localhost:8000/versions
```
