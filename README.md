# Lap Time Lab

An independent educational demonstration of a predictive analytics workflow, from fictional observations to model comparison and an interactive dashboard.

**All observations, event identifiers, features, time values and performance metrics are independently generated for this example.** The demo contains no real race data, production model, original project history, credentials or external data source. It is not affiliated with any racing series or rights holder, and its displayed results are not evidence of real-world forecasting performance.

## What the example demonstrates

- Reproducible synthetic data generation (fixed random seed).
- A gradient-boosting regression model trained on fictional seasons 1 and 2, evaluated on seasons 3 and 4.
- A simple benchmark: a reference value plus the average historical gap, estimated exclusively from training observations.
- Absolute percentage error (APE) per fictional event, with a season filter and mean APE for both methods. APE = 100 × |prediction − actual| / actual.
- A downloadable evaluation CSV labelled as synthetic data.

## Structure

`metrics.py` creates, splits, fits and evaluates the example. `app.py` provides the Streamlit interface. `tests/test_smoke.py` checks the synthetic data and dashboard filter.

## Run locally

Python 3.12 recommended.

```bash
pip install -r requirements.txt
python -m streamlit run app.py
python -m unittest discover -s tests -v
```

## Feedback

Ideas for more meaningful benchmark design, model validation, useful dashboard insights and UI improvements are welcome. This is a deliberately simplified demonstration, not a copy of the underlying production-scoring project.
