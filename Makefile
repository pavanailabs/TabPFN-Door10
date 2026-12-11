PY ?= .venv/bin/python

.PHONY: setup data gold route eval baselines score

setup:
	uv venv -p 3.12 .venv
	uv pip install -p .venv -r requirements.txt

data:
	"$(PY)" src/data.py

gold:
	"$(PY)" eval/gold.py

route:
	"$(PY)" eval/run.py --route-only --repeats 3

eval:
	"$(PY)" eval/run.py --arm A

baselines:
	"$(PY)" eval/run.py --arm B1 --kind prediction
	"$(PY)" eval/run.py --arm B2 --kind prediction

score:
	"$(PY)" eval/score.py
