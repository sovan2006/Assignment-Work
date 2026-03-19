# 📱 Edge Deployment Plan

## 🎯 Goal

Run system efficiently on mobile / offline devices

---

## ⚙️ Model Strategy

* Use lightweight models:

  * TF-IDF + Logistic Regression
  * DistilBERT (quantized)

---

## ⚡ Optimization

* Quantization (reduce size)
* ONNX conversion
* Reduce vocab size

---

## 📊 Trade-offs

| Factor   | Tradeoff   |
| -------- | ---------- |
| Accuracy | ↓ slightly |
| Speed    | ↑          |
| Size     | ↓          |

---

## ⏱️ Latency

* Target: <100ms per prediction

---

## 🔋 On-device Benefits

* Privacy (no cloud)
* low latency
* offline support

---

## 🔥 Final Thought

Edge deployment prioritizes **efficiency + privacy over perfect accuracy**
