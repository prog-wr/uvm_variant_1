run:
	python src/assembler.py examples/spec.csv out.bin --test

test:
	python -m unittest discover -s tests

copy:
	python src/assembler.py examples/copy.csv copy.bin
	python src/interpreter.py copy.bin dump.json 100 204
