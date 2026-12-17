.PHONY: build test demo grafico serve assets check clean

build:
	python3 -m compileall -q src tests tools

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1032 demo

grafico:
	./bin/ara1032 grafico assets/grafico.svg

serve:
	./bin/ara1032 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1032 demo
	./bin/ara1032 atlas exemplo/atlas.json
	./bin/ara1032 grafico /tmp/grafico-1032.svg
	diff assets/grafico.svg /tmp/grafico-1032.svg

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
