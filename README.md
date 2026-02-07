# Healthcare Provider Fraud Detection

A machine learning project developed for the Centers for Medicare & Medicaid Services (CMS) to identify fraudulent healthcare providers using data-driven classification models. Healthcare fraud costs the U.S. healthcare system over $68 billion annually, and this system addresses the limitations of existing rule-based detection methods.

## Project Overview

This project implements an end-to-end fraud detection pipeline that analyzes anonymized Medicare claims data to identify providers engaging in fraudulent activities such as billing for services never rendered, upcoding, unbundling procedures, and submitting claims for deceased patients.

## Key Features

- **Multi-table Data Integration**: Combines beneficiary demographics, inpatient claims, outpatient claims, and provider-level fraud labels
- **Class Imbalance Handling**: Addresses severe class imbalance (approximately 10% fraudulent providers) using advanced techniques including class weighting, oversampling, and cost-sensitive learning
- **Model Comparison**: Implements and compares multiple algorithms including Gradient Boosting, Random Forest, and Logistic Regression
- **Explainable AI**: Provides interpretable predictions suitable for investigators and regulatory review
- **Comprehensive Evaluation**: Uses precision, recall, F1-score, ROC-AUC, and PR-AUC metrics appropriate for imbalanced classification problems

## Dataset

The project uses the Healthcare Provider Fraud Detection dataset from Kaggle, containing:
- Beneficiary demographics and chronic conditions
- Inpatient hospital admission claims with financial and procedural details
- Outpatient claim data for visits, tests, and minor procedures
- Provider-level fraud labels (Yes/No)

## Repository Structure

```
fraud_detection_project/
├── README.md
├── data/                    # Dataset storage
├── notebooks/               # Jupyter notebooks
│   ├── 01_data_exploration_and_feature_engineering.ipynb
│   ├── 02_modeling.ipynb
│   └── 03_evaluation.ipynb
└── reports/                 # Documentation
    ├── technical_report.pdf
    └── presentation.pptx
```

## Methodology

The solution follows a structured machine learning pipeline:

1. **Data Exploration**: Comprehensive analysis of data relationships, quality assessment, and exploratory visualizations comparing fraudulent vs. legitimate providers
2. **Feature Engineering**: Aggregation of claim-level information into provider-level features using statistical summaries (counts, means, ratios, percentages)
3. **Model Development**: Training and tuning of multiple algorithms with rigorous validation procedures
4. **Evaluation**: Error analysis including case studies of false positives and false negatives, with discussion of model limitations and potential improvements

## Results

The model successfully identifies high-risk providers while maintaining interpretability and minimizing false positives. Detailed performance metrics, confusion matrices, and error analysis are documented in the technical report.

## Technologies

- Python
- Pandas, NumPy
- Scikit-learn
- Jupyter Notebooks

## Getting Started

1. Clone this repository
2. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/rohitrox/healthcare-provider-fraud-detection-analysis)
3. Place the dataset files in the `data/` directory
4. Open and run the notebooks in sequence: `01_data_exploration_and_feature_engineering.ipynb`, `02_modeling.ipynb`, `03_evaluation.ipynb`

## License

This project was developed as part of a capstone machine learning course with Data Orbit.
