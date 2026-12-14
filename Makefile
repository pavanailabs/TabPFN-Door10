PY ?= .venv/bin/python

.PHONY: setup data gold route eval eval2 baselines jev holdout score report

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

eval2:
	"$(PY)" eval/run.py --arm A --kind prediction --first-repeat 2

baselines:
	"$(PY)" eval/run.py --arm B1 --kind prediction
	"$(PY)" eval/run.py --arm B2 --kind prediction

jev:
	"$(PY)" eval/jev_route.py --repeats 3

holdout:
	"$(PY)" eval/jev_route.py --questions eval/questions_holdout.csv --out results/holdout_jev.csv --repeats 3
	"$(PY)" eval/run.py --route-only --questions eval/questions_holdout.csv --runs results/holdout_runs.csv
	"$(PY)" eval/holdout.py

score:
	"$(PY)" eval/score.py

report:
	"$(PY)" eval/report.py
