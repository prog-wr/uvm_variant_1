run:
	python src/assembler.py examples/spec.csv out.bin --test

test:
	python -m unittest discover -s tests

copy:
	python src/assembler.py examples/copy.csv copy.bin
	python src/interpreter.py copy.bin dump.json 100 204

neg:
	python src/assembler.py examples/neg.csv neg.bin
	python src/interpreter.py neg.bin dump.json 100 300

vector:
	python src/assembler.py examples/vector.csv vector.bin
	python src/interpreter.py vector.bin dump.json 100 106
