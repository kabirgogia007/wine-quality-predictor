# VinoVeritas

[Try the wine comparison lab](https://kabirgogia007.github.io/wine-quality-predictor/)

Pick two real samples, adjust their chemistry and compare predicted sensory ratings. Each sensitivity shows the score change when one value is replaced by its training median. Effects can overlap. The browser evaluates the exported regression trees locally, so the public site needs no API key or running server.

## Browser app

From the repository root, use Node 22.12+ and npm.

```sh
cd frontend
npm ci
npm test
npm run dev
```

Use the URL printed by Vite. For a production preview, run `npm run build` followed by `npm run preview`. Keep the sibling backend directory because the build imports its numeric model, charts and report.

## Optional Python API

From a second terminal at the repository root, use Python 3.12 in a virtual environment.

```sh
cd backend
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn server:app --reload
```

Open [API docs](http://localhost:8000/docs). GET /features returns the inputs, ranges and samples. POST /predict takes a JSON object with a features dictionary of all eleven measurements. Use `python -m streamlit run streamlit_app.py` for the alternative Python UI.

## Reproduce the model

In backend, run `python train_model.py` to download the UCI archive, verify its checksum and regenerate model.json, feature_names.json, metrics.json and the report. You can pass a local archive path instead. Retraining overwrites those artifacts. The script compares every exported prediction with scikit-learn. Rebuild the frontend after training.

The two tables contain 6,497 samples. A seeded group split keeps duplicate measurement vectors out of the opposite partition. The model uses histogram gradient boosting. [Report and attribution](backend/Wine_Quality_Report.md) includes held-out errors and a median baseline. A prediction is a statistical estimate for Vinho Verde, not a tasting assessment.
