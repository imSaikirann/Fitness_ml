
# Fitness Tracking with Nutrition — ML Calorie Prediction Platform

## Overview

This project is an **Integrated Fitness Tracking and Nutrition Recommendation System** that predicts a user’s daily calorie requirement using Machine Learning based on personal health parameters and activity levels.

The system provides an interactive **Streamlit dashboard** where users enter fitness data such as age, weight, height, and daily steps, and the trained ML model predicts recommended calorie intake.

---

## Features

* Fitness data input dashboard
* Machine Learning calorie prediction using Random Forest
* Lightweight dataset (auto-generated for demo)
* Streamlit interactive UI
* Easy deployment (Docker / Local)

---

## Project Structure

```
fitness-ml-platform/
│
├── app.py                # Streamlit UI application
├── model_training.ipynb  # Notebook for training demo model
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── data/
    └── sample_data.csv
```

---

## Requirements

Python 3.9+

Libraries:

* streamlit
* pandas
* scikit-learn

Install manually:

```bash
pip install streamlit pandas scikit-learn
```

OR

```bash
pip install -r requirements.txt
```

---

## Run Project (Without Docker)

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Run application

```bash
streamlit run app.py
```

3. Open browser:

```
http://localhost:8501
```

---

## Run Project (Using Docker)

Start container:

```bash
docker run -p 8501:8501 -v $(pwd):/workspace -it python:3.10
```

Inside container:

```bash
pip install -r requirements.txt
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

Then open:

```
http://localhost:8501
```

---

## Machine Learning Model

The system uses a **Random Forest Regressor** trained on synthetic health data including:

* Age
* Weight
* Height
* Daily Steps

The model predicts:

**Recommended daily calorie intake**

based on metabolic estimation and activity level.

---

## Future Improvements

* Nutrition meal recommendation module
* Charts for weekly calorie tracking
* Wearable device integration
* Real dataset training
* Mobile app deployment

---

