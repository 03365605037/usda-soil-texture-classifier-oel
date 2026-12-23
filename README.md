# USDA Soil Texture Classifier

A Python and Streamlit educational app that classifies soil from sand, silt, and
clay percentages and plots the sample on a ternary triangle.

**Project link:**
https://github.com/03365605037/usda-soil-texture-classifier-oel

The app source is available here, but a live hosted app has not yet been
deployed.

## Run on a laptop

Requires Python 3.9 or newer.

```bash
python -m venv .venv
```

Activate the virtual environment:

- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the app at `http://localhost:8501`.

## Deploy online with Streamlit Community Cloud

1. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) using a
   GitHub account that can access this repository.
2. Choose **Create app**, select this repository and its `main` branch.
3. Set the main file path to `app.py`, then deploy.
4. Use the URL provided by Streamlit as the live app link. Replace the
   repository link in the report with this live URL if required.

Online deployment requires the repository owner to authorize the hosting
service; it cannot be completed from this project alone.

## Validation and limitations

The app checks that each component is between 0 and 100 and that the total is
100% (within 0.01 percentage point). The classifier is intended for teaching;
verify boundary samples with the official USDA-NRCS calculator.

Run the focused tests with:

```bash
python -m unittest discover -s tests -v
```

## Project files

- `app.py` - Streamlit interface and USDA ternary plot
- `soil_classifier.py` - validation and textural-class rules
- `tests/` - focused classifier tests
- `OEL_Lab_Report.md` - separate lab report with title page
