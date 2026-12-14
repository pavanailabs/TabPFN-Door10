PY ?= .venv/bin/python

.PHONY: setup data gold route eval eval2 baselines jev holdout score report
.PHONY: divvy-data divvy-gold divvy-eval divvy-jev divvy-score divvy-report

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

# second table: Chicago bike share
C = --questions eval/questions_divvy.csv --runs results/divvy_runs.csv --data data/divvy_to_2024-10-20.csv --tag divvy

divvy-data:
	"$(PY)" src/data_divvy.py

divvy-gold:
	"$(PY)" eval/gold_divvy.py

divvy-eval:
	"$(PY)" eval/run.py --arm A $(C)
	"$(PY)" eval/run.py --arm A --kind prediction --first-repeat 2 $(C)
	"$(PY)" eval/run.py --arm B1 --kind prediction $(C)
	"$(PY)" eval/run.py --arm B2 --kind prediction $(C)
	"$(PY)" eval/run.py --route-only --repeats 3 $(C)

divvy-jev:
	"$(PY)" eval/jev_route.py --questions eval/questions_divvy.csv --out results/divvy_jev.csv --data data/divvy_to_2024-10-20.csv --time-col started_at --repeats 3

divvy-score:
	"$(PY)" eval/score_divvy.py

divvy-report:
	"$(PY)" eval/report_divvy.py
