.PHONY: run test

run:
	PYTHONPATH=src python -m streamlit run app.py

test:
	PYTHONPATH=src python -m pytest -v