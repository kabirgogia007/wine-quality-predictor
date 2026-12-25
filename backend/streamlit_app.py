
import streamlit as st
import pandas as pd

from model import ROOT, load_model, predict
import json


# ------------------------------------------------------------------------------
# 1. Configuration & Styling
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="VinoVeritas | Premium Wine Quality Estimator",
    page_icon="🍷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Theme Colors
PRIMARY_COLOR = "#800020"  # Burgundy
SECONDARY_COLOR = "#FFD700"  # Gold
BACKGROUND_COLOR = "#1E1E1E" # Dark Gray
TEXT_COLOR = "#F5F5F5"

# Custom CSS for that "Classy Wine" feel
st.markdown(f"""
<style>
    .stApp {{
        background-color: {BACKGROUND_COLOR};
        color: {TEXT_COLOR};
    }}
    .stButton>button {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border-radius: 8px;
        border: 1px solid {SECONDARY_COLOR};
        font-weight: bold;
    }}
    div[data-testid="stSidebar"] {{
        background-color: #2b2b2b;
        border-right: 1px solid {SECONDARY_COLOR};
    }}
    h1, h2, h3 {{
        color: {SECONDARY_COLOR} !important;
        font-family: 'Playfair Display', serif;
    }}
    .wine-card {{
        background-color: #2b2b2b;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid {PRIMARY_COLOR};
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 2. Load Resources
# ------------------------------------------------------------------------------
model = load_model()
feature_names = model["features"]
metrics = json.loads((ROOT / "metrics.json").read_text())
st.sidebar.title("Wine characteristics")
input_data = {}
for i, name in enumerate(feature_names):
    step = [0.1, 0.005, 0.01, 0.1, 0.001, 0.5, 0.5, 0.00001, 0.01, 0.01, 0.1][i]
    input_data[name] = st.sidebar.slider(name.replace("_", " "), model["minimum"][i],
        model["maximum"][i], model["samples"][0][i], step, format="%.5f" if i == 7 else "%.3f")

st.title("VinoVeritas")
tab1, tab2, tab3 = st.tabs(["Prediction", "Data insights", "Model info"])
with tab1:
    if input_data["free_sulfur_dioxide"] > input_data["total_sulfur_dioxide"]:
        st.warning("Free sulfur dioxide cannot exceed total sulfur dioxide.")
    else:
        st.metric("Estimated sensory score", f"{predict(list(input_data.values())):.1f} / 10")
        st.dataframe(pd.DataFrame([input_data]))
with tab2:
    for chart in ("histograms", "correlation", "quality_dist"):
        st.image(str(ROOT / f"eda_{chart}.png"))
with tab3:
    st.json(metrics)
