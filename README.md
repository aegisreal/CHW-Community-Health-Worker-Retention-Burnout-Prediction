# Community Health Worker (CHW) Attrition Risk Prediction

Predicts which community health workers are at risk of attrition from visit load and payment-delay patterns so programs can intervene early.

## Overview
This repository is another project, part of my AI for Health Financing portfolio. It is a self-contained, runnable Python implementation using **simulated data** to demonstrate the approach end-to-end. Swap the synthetic data generator for your own dataset (real claims, enrollments, or budgets) to plug into a real deployment.

## Getting started
```bash
# 1. (Recommended) create a virtual environment
python -m venv .venv
# Windows: .venv\Scripts\activate   |  macOS/Linux: source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the demo
python main.py
```

## Repository structure
```
.
├── main.py          # runnable pipeline (simulate -> model -> output)
├── requirements.txt # Python dependencies
└── README.md        # this file
```

## Notes & limitations
- Uses synthetic data to demonstrate the methodology; results are illustrative, not production figures.
- For real deployment, replace the simulated data with anonymized administrative/claims data.
- Thresholds and weights are indicative and should be calibrated to your country's context.
