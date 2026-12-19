.PHONY: test sim word verify clean
test:
	python3 -m unittest discover -s tests -v
sim:
	python3 -m irradiated_insight.cli --text INSIGHT --modulation QPSK
word:
	python3 -m irradiated_insight.cli --word CAPSULECRAFT
verify:
	python3 -m irradiated_insight.cli --bcode B-9.0.m3.T1
clean:
	rm -rf irradiated_insight/__pycache__ tests/__pycache__
