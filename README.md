<div align="center">

# ◐ Weather Predictor

### Atmospheric Classification Studio powered by Machine Learning & Streamlit

![Python](https://img.shields.io/badge/Python-3.11-18181B?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-18181B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.9.0-18181B?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-18181B?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-18181B?style=for-the-badge&logo=numpy&logoColor=white)

</div>

---

## Overview

**Weather Predictor** is an interactive atmospheric forecasting dashboard built with **Python**, **Scikit-learn**, and **Streamlit**. Backed by a pre-trained Logistic Regression model (`wp.pkl`), it classifies five weather regimes (`sun`, `rain`, `drizzle`, `snow`, and `fog`) from four meteorological parameters and dynamically shifts its color palette, volumetric stage animations, and telemetry metrics in real time.

---

## Interface Preview

<p align="center">
  <img src="demo.png" alt="Weather Predictor Dashboard Preview" width="100%" />
</p>

---

## Key Features

* **Adaptive Atmospheric Stage:** A full-bleed hero viewport with custom pure-CSS volumetric animations—rotating solar shafts and floating motes for clear skies, dual-depth angled rain streaks, aurora-lit parallax snowfall, drifting coastal fog banks, and a standby horizon arc.
* **Curated Atmospheric Themes:** Automatically transitions the page mesh background, hero gradient, and UI accents across six calibrated palettes (`standby`, `sun`, `rain`, `drizzle`, `snow`, and `fog`).
* **One-Click Calibrated Scenarios:** Instant preset buttons (**Golden Sun**, **Pacific Rain**, **Alpine Snow**, and **Cool Calm**) let you preview distinct classifications and animations without manually adjusting sliders.
* **Bento Telemetry Strip:** Displays a proportional **Thermal Spectrum** bar (`-30°C` to `60°C` scale), live precipitation intensity classification, and Beaufort wind force labels.
* **Classification Confidence Matrix:** Computes and ranks probability percentages across all five weather classes via `predict_proba()`.
* **Cached Inference & Guardrails:** Uses `@st.cache_resource` to keep `wp.pkl` loaded in memory and catches invalid inputs (such as minimum temperature exceeding maximum temperature) or missing model files gracefully.

---

## Calibrated Scenarios

| Preset | Precipitation (mm) | Max Temp (°C) | Min Temp (°C) | Wind (km/h) | Predicted Regime |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Golden Sun** | `0.0` | `28.0` | `14.0` | `8.5` | Clear Skies (`sun`) |
| **Pacific Rain** | `22.0` | `14.5` | `9.0` | `24.0` | Active Rainfall (`rain`) |
| **Alpine Snow** | `18.0` | `-3.5` | `-11.0` | `20.0` | Alpine Snowfall (`snow`) |
| **Cool Calm** | `0.0` | `2.0` | `0.5` | `0.0` | Coastal Fog (`fog`) |

---

## Input Parameters

| Parameter | Range | Step | Default | Unit |
| :--- | :---: | :---: | :---: | :---: |
| **Maximum Temperature** | `-30.0 – 60.0` | `0.5` | `26.0` | °C |
| **Minimum Temperature** | `-30.0 – 60.0` | `0.5` | `15.0` | °C |
| **Precipitation** | `0.0 – 100.0` | `0.1` | `0.0` | mm |
| **Wind Velocity** | `0.0 – 150.0` | `0.5` | `9.0` | km/h |

---

## Model & Dataset

| Component | Details |
| :--- | :--- |
| **Algorithm** | Logistic Regression (`sklearn.linear_model.LogisticRegression`) |
| **Dataset** | `wp_data.csv` — `1,461` historical daily weather records |
| **Target Classes** | `drizzle`, `fog`, `rain`, `snow`, `sun` |
| **Train / Test Split** | `80%` Training / `20%` Testing (`test_size=0.2`, `random_state=0`) |
| **Test Accuracy** | `80.89%` (`237 / 293` test samples matched) |
| **Serialized Model** | `wp.pkl` (`scikit-learn==1.9.0`) |

---

## Project Structure

```text
Weather_Prediction_Model/
├── main5.py                   # Streamlit web application
├── Weather Prediction.ipynb   # Data preprocessing, training & evaluation notebook
├── wp.pkl                     # Pre-trained Logistic Regression model
├── wp_data.csv                # Weather dataset (1,461 records)
├── requirements.txt           # Pinned Python dependencies
├── demo.png                   # Dashboard preview screenshot
└── README.md                  # Project documentation
