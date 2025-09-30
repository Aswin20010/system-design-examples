# Run services
url:
	uvicorn src.url_shortener.api:app --reload --port 8100

chat:
	uvicorn src.chat_service.api:app --reload --port 8200

reco:
	uvicorn src.reco_system.api:app --reload --port 8300

# Run all tests
test:
	pytest -q

# Install in dev mode
install:
	pip install -e ".[dev]"
