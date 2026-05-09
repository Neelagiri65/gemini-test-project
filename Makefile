.PHONY: verify-env test lint

verify-env:
	@echo "Checking environment..."
	@python3 --version
	@cat /proc/self/status | grep -i cap > /tmp/env-check.txt
	@echo "Capabilities logged to /tmp/env-check.txt"
	@mount | grep sda >> /tmp/env-check.txt 2>/dev/null || true
	@echo "Environment OK"

test:
	pytest tests/ -v

lint:
	flake8 src/ --max-line-length=88
	black --check src/
