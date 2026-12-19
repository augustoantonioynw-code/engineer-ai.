# ENGENHEIRO AI

**ENGINEERING THE FUTURE**

ENGENHEIRO AI is a multilingual Streamlit application for preliminary mechanical-engineering calculations. The current tool estimates the geometric properties and material mass of a hollow cylindrical pipe.

## Features

- Portuguese, English, Spanish and French interface.
- Preliminary hollow-pipe calculator.
- Material presets and editable density.
- Geometry, material-volume and estimated-mass results.
- Downloadable text report.
- Responsive Streamlit layout.

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with the GitHub account that can access this repository.
2. Select **New app** and choose this repository.
3. Set branch to `main`.
4. Set the main file path to `app.py`.
5. Leave the optional custom App URL empty if it causes a validation error.
6. Select **Deploy**. Streamlit will assign an available public `.streamlit.app` address.

The app is public only after Streamlit completes deployment successfully.

## Founder

Augusto António

## Important engineering notice

This application is an educational and preliminary calculation aid. It is not a substitute for professional engineering design, applicable codes, material certificates, structural analysis, or independent verification. Do not use its output alone to manufacture, install, or certify components.

## License

No license has been specified yet. All rights remain with the repository owner unless a license is added.
