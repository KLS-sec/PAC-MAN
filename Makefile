.PHONY: all install run debug clean fclean lint lint-strict re

UV = uv run
PYTHON = python3 -m
MAIN = src

all: install run

install:
	@uv sync

run:
	$(UV) $(PYTHON) $(MAIN) pac-man.py config.json
clean:
	rm -rf __pycache__ */__pycache__

fclean: clean
	rm -rf .venv

lint:
	$(UV) flake8 --exclude=.venv .
	$(UV) mypy . --exclude_gitignore

#lint:
#	$(UV) flake8 --exclude=.venv src
#	$(UV) mypy src --exclude_gitignore

lint-strict:
	$(UV) flake8 --exclude=.venv .
	$(UV) mypy . --strict --exclude_gitignore

#lint-strict:
#	$(UV) flake8 --exclude=.venv src
#	$(UV) mypy src --strict --exclude_gitignore

re: fclean install