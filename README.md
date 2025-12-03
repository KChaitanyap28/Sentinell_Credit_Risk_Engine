# Sentinell: AI-Driven Credit Risk Engine & Stress Testing Simulator

![Dashboard Preview](06_Reports/PowerBI_Demo.gif)

## 📌 Project Overview
**Goal:** As an MBA student specializing in Finance & Analytics, I identified a critical gap in traditional credit scoring: *High Accuracy often masks Low Recall for Defaults.*
Using the **LendingClub Loan Dataset** (100k+ records), I built an end-to-end Risk Engine that prioritizes the "Cost of Error" by aggressively identifying high-risk borrowers.

**Business Impact:**
*   **Risk Mitigation:** Improved **Bad Loan Recall from 10% to 65%** using `scale_pos_weight` in XGBoost, potentially saving millions in toxic asset write-offs.
*   **Compliance Ready:** Implemented **SHAP (Explainable AI)** to interpret model decisions, ensuring regulatory transparency (e.g., explaining why a loan was rejected).
*   **Strategic Simulation:** Built a **Macro-Economic Stress Tester** in Power BI, allowing executives to simulate portfolio losses under 0-50% market crash scenarios.

## 🛠️ Tech Stack
*   **Data Warehouse:** PostgreSQL (Star Schema, Normalized Tables).
*   **Machine Learning:** Python (XGBoost, Scikit-Learn, Imbalanced-Learn).
*   **Explainability:** SHAP (Shapley Additive Explanations).
*   **Visualization:** Microsoft Power BI (DAX, What-If Parameters, Disconnected Tables).

## 📊 Key Features
1.  **AI Credit Scoring Model:**
    *   Trained on 100,000+ historical loans.
    *   Engineered "Expert Features" like *Credit History Length* and *Balance-to-Income Ratio*.
2.  **Dynamic Stress Testing:**
    *   Implemented a "What-If" parameter in Power BI to calculate `Simulated Loss` dynamically based on user input.
3.  **Explainable Logic:**
    *   SHAP Analysis revealed that **Interest Rates** and **Grade** are the primary drivers of risk, while **Mortgage Ownership** inversely correlates with default probability.

## 📂 Project Structure
*   `02_SQL_Scripts/`: Database Schema and Analytical Queries.
*   `03_Notebooks/`: Python ETL (Data Cleaning) and ML Modeling (XGBoost).
*   `04_Models/`: Serialized Model (`.pkl`) for production use.
*   `06_Reports/`: Strategic PDF Report and SHAP Analysis plots.

## ⚙️ Replication Steps
*Note: The raw data is not included due to size constraints.*
1.  Download the dataset from [Kaggle: Lending Club Loan Data](https://www.kaggle.com/datasets/wordsforthewise/lending-club).
2.  Load the data into **PostgreSQL** using `03_Notebooks/db_loader.ipynb`.
3.  Train the model using `03_Notebooks/risk_model.ipynb`.
4.  Open `Sentinell_Dashboard.pbix` in Power BI and connect to your local database.

---
*  Created by P. Krishna Chaitanya