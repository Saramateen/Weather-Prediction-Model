<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1324,50:1E3A6D,100:D97736&height=220&section=header&text=Weather%20Predictor&fontSize=52&fontColor=F8FAFC&fontAlignY=38&desc=Atmospheric%20Classification%20Studio&descAlignY=60&descSize=18&animation=fadeIn" alt="Weather Predictor Banner" />

<br/>

![Python](https://img.shields.io/badge/Python-3.11-0F172A?style=for-the-badge&logo=python&logoColor=FBBF24)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-0F172A?style=for-the-badge&logo=streamlit&logoColor=FF4B4B)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.9.0-0F172A?style=for-the-badge&logo=scikit-learn&logoColor=38BDF8)
![Accuracy](https://img.shields.io/badge/Test_Accuracy-80.89%25-0F172A?style=for-the-badge&logo=checkmarx&logoColor=2DD4BF)

<br/>

<p>
  <strong>An interactive ML weather forecasting studio built with Python, Scikit-learn, and Streamlit.</strong><br/>
  Classifies five atmospheric regimes in real time — adapting its color palette, volumetric CSS animations, and telemetry on every forecast.
</p>

<p>
  <a href="#-interface-preview">Preview</a> •
  <a href="#-highlights">Highlights</a> •
  <a href="#-atmospheric-regimes">Regimes</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-technical-specs--structure">Specs & Structure</a> •
  <a href="#-run-locally">Run Locally</a>
</p>

</div>

---

## 📸 Interface Preview

<div align="center">
  <img src="demo.png" alt="Weather Predictor Dashboard Preview" width="96%" />
  <br/>
  <sub><i>Adaptive hero viewport, live Thermal Spectrum bar, Beaufort wind indicator, and real-time class probability matrix.</i></sub>
</div>

> [!TIP]
> Click **Golden Sun**, **Pacific Rain**, **Alpine Snow**, or **Cool Calm** inside the app to preview four distinct weather classifications and live animations immediately.

---

## ✨ Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🌤️ Volumetric Atmospheric Stage</h3>
      Pure-CSS multi-layer weather motion inside a dedicated hero viewport — rotating solar rays, dual-depth angled rainfall, aurora-lit parallax snow, and drifting coastal fog banks.
    </td>
    <td width="50%" valign="top">
      <h3>🎨 Adaptive Palette Engine</h3>
      Automatically transitions the mesh backdrop, hero gradient, and CTA accents across six curated themes: <code>standby</code>, <code>sun</code>, <code>rain</code>, <code>drizzle</code>, <code>snow</code>, and <code>fog</code>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📊 Bento Telemetry Strip</h3>
      Plots your exact temperature window proportionally on a global <code>-30°C → 60°C</code> Thermal Spectrum bar alongside live precipitation tiers and Beaufort wind force labels.
    </td>
    <td width="50%" valign="top">
      <h3>🧠 Live Confidence Matrix</h3>
      Runs cached Logistic Regression inference (<code>@st.cache_resource</code>) and visualizes ranked <code>predict_proba()</code> confidence bars across all five weather classes with thermal validation.
    </td>
  </tr>
</table>

---

## 🌈 Atmospheric Regimes

| Preset | Regime | Palette | Trigger Profile (`PPT` · `Max` · `Min` · `Wind`) |
| :--- | :--- | :--- | :--- |
| **Golden Sun** | ![Clear Skies](https://img.shields.io/badge/Clear_Skies-FBBF24?style=flat-square) | Cobalt & Amber | `0.0 mm` · `28.0°C` · `14.0°C` · `8.5 km/h` |
| **Pacific Rain** | ![Active Rainfall](https://img.shields.io/badge/Active_Rainfall-38BDF8?style=flat-square) | Deep Navy & Cyan | `22.0 mm` · `14.5°C` · `9.0°C` · `24.0 km/h` |
| **Alpine Snow** | ![Alpine Snowfall](https://img.shields.io/badge/Alpine_Snowfall-A5F3FC?style=flat-square) | Indigo & Aurora Ice | `18.0 mm` · `-3.5°C` · `-11.0°C` · `20.0 km/h` |
| **Cool Calm** | ![Coastal Fog](https://img.shields.io/badge/Coastal_Fog-F4A2C5?style=flat-square) | Twilight Plum & Rose | `0.0 mm` · `2.0°C` · `0.5°C` · `0.0 km/h` |
| *Custom* | ![Light Drizzle](https://img.shields.io/badge/Light_Drizzle-2DD4BF?style=flat-square) | Fjord Teal | Dynamic via interactive sensor sliders |

---

## ⚙️ Architecture

```mermaid
flowchart LR
    A["🎚️ 4 Sensor Sliders<br/>& Quick Presets"] --> B{"🛡️ Thermal<br/>Guardrail"}
    B -- "Min > Max" --> C["⚠️ Inline Alert"]
    B -- "Valid" --> D["🧠 Cached Model<br/>wp.pkl (LR)"]
    D --> E["🌤️ Volumetric Stage<br/>+ Adaptive Theme"]
    D --> F["📊 Bento Telemetry<br/>& Probability Matrix"]
```

---

## 📂 Technical Specs & Structure

<details>
<summary><strong>🎚️ Input Parameter Ranges</strong></summary>

| Parameter | Range | Step | Default | Unit |
| :--- | :---: | :---: | :---: | :---: |
| **Maximum Temperature** | `-30.0 – 60.0` | `0.5` | `26.0` | °C |
| **Minimum Temperature** | `-30.0 – 60.0` | `0.5` | `15.0` | °C |
| **Precipitation** | `0.0 – 100.0` | `0.1` | `0.0` | mm |
| **Wind Velocity** | `0.0 – 150.0` | `0.5` | `9.0` | km/h |

</details>

<details>
<summary><strong>🧪 Model & Dataset Metrics</strong></summary>

* **Algorithm:** Logistic Regression (`sklearn.linear_model.LogisticRegression`)
* **Dataset:** `wp_data.csv` — `1,461` daily weather records (`5` classes: `drizzle`, `fog`, `rain`, `snow`, `sun`)
* **Train / Test Split:** `80%` Training / `20%` Testing (`test_size=0.2`, `random_state=0`)
* **Test Accuracy:** `80.89%` (`237 / 293` test predictions matched)
* **Serialized Artifact:** `wp.pkl` (`scikit-learn==1.9.0`)

</details>

<details>
<summary><strong>🗂️ Repository Layout</strong></summary>

```text
Weather_Prediction_Model/
├── main.py                    # Streamlit web application
├── Weather Prediction.ipynb   # Data preprocessing, training & evaluation notebook
├── wp.pkl                     # Pre-trained Logistic Regression classifier
├── wp_data.csv                # Historical weather dataset (1,461 records)
├── requirements.txt           # Pinned Python dependencies
├── demo.png                   # Application preview screenshot
└── README.md                  # Project documentation
```

</details>

---

## 🚀 Run Locally

Make sure **Python 3.11+** is installed, then run:

```bash
# 1. Clone the repository
git clone [https://github.com/](https://github.com/Saramateen/Weather-Prediction-Model)
cd Weather_Prediction_Model

# 2. (Recommended) Create & activate a virtual environment
# Windows:
python -m venv venv
venv\Scripts\activate
# macOS / Linux:
# python3 -m venv venv && source venv/bin/activate

# 3. Install pinned dependencies
pip install -r requirements.txt

# 4. Launch the application
streamlit run main.py
```

Open the local URL printed in your terminal (default: `http://localhost:8501`) in your browser.

<br/>

<div align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:D97736,50:1E3A6D,100:0B1324&height=110&section=footer" alt="Footer Banner" />
</div>
