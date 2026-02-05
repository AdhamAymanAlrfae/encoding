# Categorical Encoding in Machine Learning

This repository demonstrates the three most important encoding methods used in machine learning:

- Ordinal Encoding
- One-Hot Encoding
- Target Encoding (with smoothing and cross-validation)

These techniques are essential because most machine learning models cannot work directly with categorical text data.


#### Article

This repository accompanies my blog post explaining categorical encoding in some detail.

Read the full article on Medium:  
https://medium.com/@adham_ayman/categorical-encoding-43a0de6363cc

---

## Dataset

This repository includes a custom practice dataset:

**File:** `encoding_practice_data_v2.csv`

It contains realistic customer data such as:

| Feature | Description |
|--------|-------------|
| gender | Male or Female |
| education_level | High School → Associate → Bachelor's → Master's → PhD |
| employment_status | Full-time, Part-time, Self-employed, Unemployed |
| city | Customer city (50+ cities, high cardinality feature) |
| product_category | Product type |
| payment_method | Payment method used |
| customer_tier | Bronze → Silver → Gold → Platinum |
| satisfaction_level | Dissatisfied → Neutral → Satisfied → Very Satisfied |
| credit_score_range | Poor → Fair → Good → Very Good → Excellent |
| purchase_amount | Purchase amount in USD |
| will_return | Target variable (Yes / No) |

This dataset was designed specifically to demonstrate when and why each encoding method should be used.

---

## Encoding Methods Covered

### 1. Ordinal Encoding
Used when categories have a natural order.

Example:
- education_level
- satisfaction_level
- customer_tier

Advantages:
- Simple
- Preserves ranking information

Risk:
- Should NOT be used on non-ordered categories

---

### 2. One-Hot Encoding
Used when categories have no natural order.

Example:
- gender
- payment_method
- product_category

Advantages:
- Safe
- No false relationships

Risk:
- Creates many columns if feature has many unique values

---

### 3. Target Encoding
Used for high-cardinality features.

Example:
- city

Advantages:
- Reduces dimensionality
- Keeps useful statistical information
- More efficient than One-Hot Encoding

Important protections used:
- Smoothing → prevents overfitting on rare categories
- Cross-validation → prevents data leakage
---
Project Structure
```bash
encoding/
│
├── encoding_practice_data_v2.csv   # Dataset
├── code.py                         # Encoding examples
├── requirements.txt                # Dependencies
└── README.md                      # Project documentation
```
---
Installation

Clone the repository:
```bash
git clone https://github.com/AdhamAymanAlrfae/encoding.git
cd encoding
```

Install dependencies:
```bash
pip install -r requirements.txt
```