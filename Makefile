run:
	python3 ssl_checker.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile ssl_checker.py

.PHONY: run test lint
