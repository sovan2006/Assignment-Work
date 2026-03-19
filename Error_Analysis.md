# ❌ Error Analysis

## Case 1: Short Input

Text: "ok"
Issue: No emotional signal
Fix: Use previous_day_mood fallback

---

## Case 2: Conflicting Signals

Text: "I feel calm"
Stress: 9
Issue: Contradiction
Fix: Give higher weight to metadata

---

## Case 3: Ambiguous Text

Text: "just another day"
Issue: unclear emotion
Fix: classify neutral + low confidence

---

## Case 4: Noisy Labels

Text positive, label negative
Fix: label smoothing

---

## Case 5: Low Reflection Quality

Issue: vague inputs reduce accuracy
Fix: weight reflection_quality

---

## Case 6: High Stress + Positive Text

Issue: mixed signals
Fix: hybrid rule override

---

## Case 7: Missing Values

Issue: incomplete context
Fix: imputation + uncertainty flag

---

## Case 8: Overlapping Emotions

restless vs overwhelmed confusion
Fix: better embeddings (BERT)

---

## Case 9: Extreme Intensity Errors

Issue: regression smoothing
Fix: classification-based intensity

---

## Case 10: Time Context Ignored

Issue: action timing mismatch
Fix: stronger time_of_day rules

---

## 🔥 Summary

Main challenges:

* ambiguity
* noise
* contradiction

Solution:

* hybrid model + rule system
* uncertainty handling
* better features (BERT)   