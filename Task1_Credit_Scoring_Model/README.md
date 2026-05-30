# 💳 Credit Scoring Model
An AI-based Machine Learning project that predicts whether a customer is creditworthy or not using historical financial data.

---

# 🛠️ Technologies Used
<p align="center">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="55" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" width="55" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" width="55" />
<img src="https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg" width="90" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg" width="55" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg" width="55" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="55" />
</p>

---

# 🚀 Features
- Creditworthiness prediction using Machine Learning
- Financial data preprocessing with null value removal
- Feature engineering from financial history
- Stratified train/test split for balanced evaluation
- Model evaluation using:
  - Accuracy
  - Precision
  - Recall
  - F1-Score
  - ROC-AUC
- Top 5 financial features ranked by importance
- Beginner-friendly and clean implementation

---

# 📊 Machine Learning Model Used
- Random Forest Classifier

---

# ⚙️ Model Configuration
| Parameter | Value |
|---|---|
| n_estimators | 100 |
| max_depth | 10 |
| random_state | 42 |
| test_size | 20% |
| stratify | Yes |

---

# 📈 Model Performance
| Metric | Class 0 (Not Creditworthy) | Class 1 (Creditworthy) |
|---|---|---|
| Precision | 0.82 | 0.81 |
| Recall | 0.47 | 0.96 |
| F1-Score | 0.60 | 0.88 |
| Accuracy | — | **81%** |
| ROC-AUC | — | **0.8282** |

---

# 🔍 Top 5 Financial Features Influencing Credit
| Rank | Feature | Importance |
|---|---|---|
| 1 | Account Balance | 12.91% |
| 2 | Credit Amount | 12.65% |
| 3 | Duration of Credit (months) | 11.06% |
| 4 | Age (years) | 9.25% |
| 5 | Payment Status of Previous Credit | 6.13% |

---

# ✅ Final Selected Model
Random Forest Classifier was selected as the final model because it achieved the highest accuracy and handled overfitting effectively through ensemble learning.

---

# 📁 Dataset
German Credit Risk Dataset

---

# ▶️ How To Run
## Install Required Libraries
```bash
pip install pandas scikit-learn
```

## Run The Project
```bash
python credit_scoring.py
```

---

# 📈 Evaluation Metrics
The project uses the following evaluation metrics:
- Accuracy Score
- Precision Score
- Recall Score
- F1 Score
- ROC-AUC Score

These metrics help evaluate the performance of the machine learning model effectively.

---

# 🌐 Connect With Me
<p align="center">
<a href="mailto:adityagautam7281@gmail.com">
<img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white" />
</a>
<a href="https://linkedin.com/in/aditya-gautam-3ba60b335">
<img src="https://img.shields.io/badge/LinkedIn-Aditya%20Gautam-blue?style=for-the-badge&logo=linkedin" />
</a>
<a href="https://github.com/TheAdityaGautam">
<img src="https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge&logo=github" />
</a>
</p>

---

# 👨‍💻 Developed By
Aditya Gautam  
Machine Learning Developer
