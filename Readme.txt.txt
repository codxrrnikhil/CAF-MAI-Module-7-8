# 🧠 Unbiased AI Pipeline — Module 7 & Module 8

## 📌 Overview

This project implements a **two-stage AI decision pipeline**:

* **Module 7 → Context & Bias Engine**
* **Module 8 → Decision Engine**

Together, they form a system that:

1. Accepts contextual information (e.g., region, hospital type)
2. Adjusts model probabilities based on context
3. Calculates bias impact
4. Produces a final decision with explanation

---

# 🧩 Architecture

```
Client
   ↓
[ Module 7: Context Engine ]
   ↓
[ Module 8: Decision Engine ]
   ↓
Final Output
```

---

# 🟦 MODULE 7 — Context & Bias Engine

## 📌 Purpose

Module 7 is responsible for:

* Accepting contextual data
* Encoding context into weights
* Adjusting prediction probabilities
* Measuring bias impact
* Explaining how context influenced results

---

## 🔗 Base Route

```
/context
```

---

## 🔹 1. Set Context

### ➤ Endpoint

```
POST /context
```

### ➤ Description

Stores contextual information that will influence predictions.

### ➤ Request Body

```json
{
  "region": "urban",
  "hospital_type": "private",
  "resource_level": "high",
  "time_of_day": "night"
}
```

### ➤ Response

```json
{
  "message": "Context set successfully",
  "context": {
    "region": "urban",
    "hospital_type": "private",
    "resource_level": "high",
    "time_of_day": "night"
  }
}
```

---

## 🔹 2. Apply Context to Probabilities

### ➤ Endpoint

```
POST /context/apply-context
```

### ➤ Description

Adjusts input probabilities using stored context.

### ➤ Request

```json
{
  "probabilities": [0.7, 0.3]
}
```

### ➤ Response

```json
{
  "original_probabilities": [0.7, 0.3],
  "adjusted_probabilities": [0.75, 0.25],
  "context_weights": {
    "region": 0.05,
    "resource_level": -0.02
  }
}
```

---

## 🔹 3. Explain Context Impact

### ➤ Endpoint

```
POST /context/explain
```

### ➤ Description

Provides a human-readable explanation of how context affected predictions.

### ➤ Response

```json
{
  "input_probabilities": [0.7, 0.3],
  "adjusted_probabilities": [0.75, 0.25],
  "applied_context": {
    "region": "urban",
    "resource_level": "high"
  },
  "context_weights": {
    "region": 0.05,
    "resource_level": -0.02
  },
  "explanation": "Confidence adjusted upward due to region"
}
```

---

## 🔹 4. Bias Score Calculation

### ➤ Endpoint

```
POST /context/bias-score
```

### ➤ Description

Calculates how much the context altered predictions.

### ➤ Response

```json
{
  "original_probabilities": [0.7, 0.3],
  "adjusted_probabilities": [0.75, 0.25],
  "bias_score": 0.05,
  "impact": "low",
  "details": "Context slightly altered prediction confidence"
}
```

---

## 🧠 Internal Components

### ✔ ContextService

* Stores context globally
* Applies context transformations

### ✔ encode_context()

* Converts context → numerical weights

### ✔ apply_context()

* Adjusts probabilities based on weights

### ✔ calculate_bias_score()

* Computes average deviation between original and adjusted probabilities

---

# 🟩 MODULE 8 — Decision Engine

## 📌 Purpose

Module 8:

* Takes probabilities (already context-adjusted)
* Selects final prediction
* Computes confidence
* Integrates bias score
* Generates explanation

---

## 🔗 Base Route

```
/decision
```

---

## 🔹 1. Final Decision

### ➤ Endpoint

```
POST /decision/final
```

### ➤ Description

Returns final decision after applying context and bias logic.

### ➤ Request

```json
{
  "probabilities": [0.7, 0.3]
}
```

### ➤ Response

```json
{
  "original_probabilities": [0.7, 0.3],
  "adjusted_probabilities": [0.75, 0.25],
  "final_decision": 0,
  "confidence": 0.75,
  "bias_score": 0.05,
  "context_weights": {
    "region": 0.05
  }
}
```

---

## 🔹 2. Explain Final Decision

### ➤ Endpoint

```
POST /decision/explain-final
```

### ➤ Description

Returns decision + natural language explanation.

### ➤ Response

```json
{
  "final_decision": 0,
  "confidence": 0.75,
  "bias_score": 0.05,
  "adjusted_probabilities": [0.75, 0.25],
  "explanation": "The model selected class 0 with moderate confidence (confidence 0.75). Context slightly influenced the decision."
}
```

---

## 🧠 Decision Logic

### ✔ Final Decision

```python
final_decision = index_of_max_probability
```

### ✔ Confidence

```python
confidence = max(adjusted_probabilities)
```

### ✔ Bias Integration

* Uses Module 7’s `calculate_bias_score`

---

# 🔗 Pipeline Flow

## Step-by-step Execution

### 1. Set Context

```
POST /context
```

### 2. Run Decision

```
POST /decision/final
```

---

## 🔄 Full Example

### Input

```json
{
  "context": {
    "region": "urban",
    "resource_level": "high"
  },
  "probabilities": [0.6, 0.4]
}
```

### Output

```json
{
  "final_decision": 0,
  "confidence": 0.72,
  "bias_score": 0.04,
  "explanation": "Context slightly influenced the decision"
}
```

---

# ⚠️ Important Notes

* Context must be set **before** calling decision endpoints
* Empty probabilities → returns default safe response
* Bias score = 0 when no context is applied

---

# 🚀 Running the Project

### Start Server

```bash
python -m uvicorn module8.app.main:app --reload
```

---

### Access API Docs

```
http://127.0.0.1:8000/docs
```

---

# 🧠 Design Highlights

* Clean separation of concerns
* Modular architecture
* Context-aware AI decisions
* Explainable outputs
* Bias quantification

---

# 🔥 Future Improvements

* Single pipeline endpoint (`/pipeline/run`)
* Persistent context storage (DB)
* Multi-model support
* Real-time bias monitoring

---

# 👨‍💻 Author Notes

This system demonstrates:

* Applied AI fairness concepts
* Backend API design with FastAPI
* Modular ML pipeline engineering

---

**End of README**
