# system-design-examples

# system-design-examples

[![CI](https://github.com/Aswin20010/system-design-examples/actions/workflows/ci.yml/badge.svg)](https://github.com/Aswin20010/system-design-examples/actions)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/api-FastAPI-teal.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Design docs + runnable mini-demos for:
- **URL Shortener**
- **Chat Service**
- **E-Commerce Recommendation System**

**Recruiter takeaway:** *Understands distributed systems & trade-offs; can turn designs into working code.*

---

## ⚡ Quickstart
```bash
# setup
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

## URL Shortener (demo)
```
uvicorn src.url_shortener.api:app --reload --port 8100
# shorten
curl -X POST localhost:8100/shorten -H "Content-Type: application/json" -d '{"url":"https://example.com"}'
# redirect
curl -i localhost:8100/r/<code>
```

## Chat Service (demo)
```
uvicorn src.chat_service.api:app --reload --port 8200
# open docs: http://127.0.0.1:8200/docs (has WebSocket echo demo)
```

## Recommendation Service (demo)
```
uvicorn src.reco_system.api:app --reload --port 8300
# get recs
curl localhost:8300/recommend?user_id=u1
```
