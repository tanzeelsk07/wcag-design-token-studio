.PHONY: test lint check run docker-build clean

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v

lint:
	python3 -m compileall -q src tests

check: lint test

docker-build:
	docker build -t wcag-design-token-studio:2.0.0 .

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	rm -rf build dist *.egg-info .pytest_cache
