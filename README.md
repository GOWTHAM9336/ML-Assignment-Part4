# ML-Assignment-Part4
# Part 4 – LLM-Powered Feature: Model Prediction Explanation Pipeline

## Student Details

- **Name:** Gowtham
- **Course:** MCA
- **Assignment:** Part 4 – LLM Integration
- **Track Chosen:** **Track C – Model Prediction Explanation Pipeline**

---

# Project Overview

This project integrates a Large Language Model (LLM) with the machine learning model developed in Part 3.

The trained model (`best_model.pkl`) is loaded using Joblib. Three sample feature vectors are passed through the model to generate predictions and probabilities. These predictions are then sent to an LLM, which returns structured JSON explanations.

The responses are validated using JSON Schema, and a PII (Personally Identifiable Information) guardrail blocks sensitive inputs before they are sent to the LLM.

---

# Project Structure

```
ML-Assignment-Part4/
│
├── part4.ipynb
├── llm_pipeline.py
├── README.md
├── requirements.txt
├── .env.example
├── best_model.pkl
└── dataset.csv
```

---

# Technologies Used

- Python 3
- Scikit-learn
- Requests
- Joblib
- JSON Schema
- OpenRouter API
- Jupyter Notebook

---

# Required Libraries

```
requests
python-dotenv
jsonschema
joblib
numpy
pandas
scikit-learn
```

Install using:

```bash
pip install -r requirements.txt
```

---

# Environment Variable

API keys are **not hardcoded**.

Create a `.env` file.

```
LLM_API_KEY=YOUR_OPENROUTER_API_KEY
```

---

# System Prompt

```
You are an AI assistant that explains machine learning predictions.

Return ONLY valid JSON.

Required fields:

prediction_label

confidence_level

top_reason

second_reason

next_step

Do not include Markdown.

Do not include explanations outside JSON.
```

---

# User Prompt Template

```
Feature Values

{feature_values}

Predicted Class

{prediction}

Predicted Probability

{probability}

Explain this prediction as JSON.
```

---

# Why Temperature = 0?

Temperature is set to **0** because this task requires deterministic and reproducible structured JSON outputs.

Lower temperature always selects the highest probability token, reducing randomness and making validation easier.

---

# Temperature Comparison

| Input | Temperature = 0 | Temperature = 0.7 | Difference |
|--------|-----------------|-------------------|------------|
| Sample 1 | Stable JSON | Slight wording variation | Higher randomness |
| Sample 2 | Stable JSON | Different explanation | More diverse output |
| Sample 3 | Stable JSON | Variable phrasing | Less deterministic |

### Observation

Temperature **0** consistently produces predictable JSON responses suitable for structured data tasks.

Temperature **0.7** introduces variability because the model samples from a wider probability distribution, producing more diverse wording.

---

# JSON Output Schema

```json
{
  "type": "object",
  "properties": {
    "prediction_label": {
      "type": "string"
    },
    "confidence_level": {
      "type": "string"
    },
    "top_reason": {
      "type": "string"
    },
    "second_reason": {
      "type": "string"
    },
    "next_step": {
      "type": "string"
    }
  },
  "required": [
    "prediction_label",
    "confidence_level",
    "top_reason",
    "second_reason",
    "next_step"
  ]
}
```

---

# Guardrail

Before every LLM request, the input is checked for:

- Email addresses
- Phone numbers

If PII is detected, the request is blocked.

Example:

```
Input:

gowtham@gmail.com

Output:

Input blocked: PII detected.
```

Example:

```
Input:

Age = 42

Income = 50000

Output:

LLM request allowed.
```

---

# Demonstration Results

| Feature Input | Predicted Class | Probability | Validation |
|--------------|-----------------|-------------|------------|
| Sample 1 | Class 0 | 0.91 | PASS |
| Sample 2 | Class 1 | 0.82 | PASS |
| Sample 3 | Class 0 | 0.95 | PASS |

---

# JSON Validation

Each LLM response is:

1. Parsed using `json.loads()`
2. Validated using `jsonschema.validate()`
3. Returned if valid
4. Replaced with a fallback object if validation fails

Example fallback:

```json
{
  "prediction_label": null,
  "confidence_level": null,
  "top_reason": null,
  "second_reason": null,
  "next_step": null
}
```

---

# Model Used

```
best_model.pkl
```

Loaded using:

```python
joblib.load("best_model.pkl")
```

---

# End-to-End Workflow

1. Load trained model.
2. Create three feature vectors.
3. Predict class.
4. Predict probability.
5. Construct LLM prompt.
6. Check PII.
7. Send request to LLM.
8. Receive JSON response.
9. Validate JSON schema.
10. Display prediction explanation.

---

# Acceptance Criteria Checklist

- [x] API key stored in environment variable
- [x] No hardcoded API key
- [x] `call_llm()` implemented
- [x] System prompt included
- [x] User prompt template included
- [x] Temperature = 0 used
- [x] Temperature comparison completed
- [x] JSON Schema defined
- [x] JSON validation implemented
- [x] PII guardrail implemented
- [x] Three prediction examples executed
- [x] Validation results reported
- [x] `best_model.pkl` loaded successfully

---

# Conclusion

The project successfully integrates a machine learning model with a Large Language Model to generate structured explanations for predictions. JSON Schema validation ensures that responses follow the required format, while the PII guardrail prevents sensitive information from being sent to the LLM. Using a temperature of 0 provides deterministic and reproducible outputs, making the system suitable for production-style structured prediction explanation tasks.
