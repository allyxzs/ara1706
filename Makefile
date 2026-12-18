.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1706 demo
grafico:
	./bin/ara1706 grafico assets/grafico.svg
serve:
	./bin/ara1706 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1706 grafico /tmp/ara1706-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1706-grafico-check.svg
	./bin/ara1706 demo > /dev/null
	./bin/ara1706 notebook exemplo/trilhas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
