# Makefile for my_advanced_lib

.PHONY: help install test coverage lint format clean build

help:
	@echo "Available commands:"
	@echo "  make install     - Install package and dev dependencies"
	@echo "  make test        - Run tests"
	@echo "  make coverage    - Run tests with coverage report"
	@echo "  make lint        - Run linters (flake8, mypy)"
	@echo "  make format      - Format code with black and isort"
	@echo "  make clean       - Remove build artifacts"
	@echo "  make build       - Build distribution packages"

install:
	pip install -e .
	pip install -r requirements-dev.txt
	pre-commit install

test:
	pytest tests/

coverage:
	pytest --cov=my_advanced_lib --cov-report=html --cov-report=term
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	flake8 src/ tests/
	mypy src/

format:
	black src/ tests/ examples/
	isort src/ tests/ examples/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build
	@echo "Distribution packages built in dist/"