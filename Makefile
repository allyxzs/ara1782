.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1782 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1782 demo
grafico:
	./bin/ara1782 grafico assets/grafico.svg
serve:
	./bin/ara1782 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1782 grafico /tmp/ara1782-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1782-grafico-check.svg
	./bin/ara1782 demo > /dev/null
	./bin/ara1782 guide exemplo/consulta.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
