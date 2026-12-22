.PHONY: all pdf check test verify clean

all: pdf

pdf:
	python3 scripts/build.py

check:
	python3 scripts/build.py --check

test:
	python3 -m unittest discover -s tests -v

verify:
	python3 scripts/potts_local_audit.py
	python3 scripts/paper_iv_examples.py
	python3 scripts/check_effective_curve_periods.py
	python3 scripts/check_single_sample_flags.py
	python3 scripts/check_cross_chart_separation.py
	python3 scripts/check_low_jet_comparisons.py

clean:
	rm -rf .build
