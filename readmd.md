

## 📌 Overview

This project builds a **decision-aware AI system** that goes beyond prediction.

The system:

* Understands emotional state
* Estimates intensity
* Recommends actions (what to do)
* Suggests timing (when to do)
* Handles uncertainty

---

## ⚙️ Tech Stack

* Python
* Scikit-learn
* TF-IDF / BERT (advanced)
* Pandas, NumPy
* Matplotlib

---

## 🧠 Approach

### 1. Feature Engineering

* Text → TF-IDF / BERT embeddings
* Metadata → stress, energy, sleep, time_of_day

### 2. Models

* Emotional State → Classification (RandomForest / XGBoost)
* Intensity → Regression (1–5 scale)

### 3. Decision Engine

Rule-based logic using:

* stress
* energy
* predicted emotion

### 4. Uncertainty Modeling

* Confidence from probability
* Flag when:

  * low confidence
  * short text
  * missing signals

---

## 📊 Evaluation

* Confusion Matrix
* Mean Absolute Error (MAE ≈ 1.1)
* Error distribution
* Feature importance

---

## 🚀 How to Run

```bash
pip install pandas numpy scikit-learn matplotlib scipy
python main.py
```

---

## 📤 Output Format

```
id,
predicted_state,
predicted_intensity,
confidence,
uncertain_flag,
what_to_do,
when_to_do
```

---

## 🧠 Key Insight

Text captures emotional meaning,
metadata provides context for decision-making.

---

## 🔥 Final Thought

> This system is designed as **decision intelligence**, not just prediction.
