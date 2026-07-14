# House Price Predictor (Linear Regression)

A simple linear regression model trained on the California Housing dataset, deployed as an interactive Streamlit app.

## Project Structure

```
linreg-project/
├── data/
│   └── raw/                  # optional local data cache
├── src/
│   ├── train.py              # loads data, trains model, saves model.pkl
│   ├── preprocess.py         # shared preprocessing (train + app)
│   └── utils.py              # metrics, plotting helpers
├── models/
│   └── model.pkl             # trained model artifact
├── app.py                    # Streamlit app entry point
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

```bash
git clone <your-repo-url>
cd linreg-project
pip install -r requirements.txt
```

## Train the Model

```bash
python src/train.py
```

This fetches the California Housing dataset, trains a `LinearRegression` model, and saves it to `models/model.pkl`.

## Run Locally

```bash
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Connect your GitHub repo.
4. Set `app.py` as the entry point.
5. Deploy.

## Model

- **Algorithm:** Linear Regression (scikit-learn)
- **Dataset:** California Housing (`sklearn.datasets.fetch_california_housing`)
- **Metrics:** RMSE, R²

## Requirements

```
streamlit
scikit-learn
joblib
numpy
pandas
```

## License

MIT