run:
	python src/assembler.py examples/spec.csv out.bin --test

test:
	python -m unittest discover -s tests
