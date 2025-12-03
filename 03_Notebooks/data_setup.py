import pandas as pd
import numpy as np

# 1. Define the specific columns we need for Risk Analysis (This saves RAM)
# We are selecting Financial info, Borrower info, and Loan Status.
cols_to_keep = [
    'id', 'loan_amnt', 'term', 'int_rate', 'installment', 'grade', 'sub_grade',
    'emp_title', 'emp_length', 'home_ownership', 'annual_inc', 'verification_status',
    'issue_d', 'loan_status', 'purpose', 'title', 'dti', 'earliest_cr_line',
    'open_acc', 'pub_rec', 'revol_bal', 'revol_util', 'total_acc', 'initial_list_status',
    'application_type', 'mort_acc', 'pub_rec_bankruptcies', 'addr_state'
]

# 2. Load the data (This might take 30-60 seconds)
print("Loading raw data... please wait.")
# We point to the file in the 01_Data folder
input_file = '../01_Data/raw_loan_data.csv'

# We use 'low_memory=False' to handle mixed data types efficiently
df = pd.read_csv(input_file, usecols=cols_to_keep, low_memory=False)

print(f"Original Data Shape: {df.shape}")

# 3. Filter the data
# We only want loans that are either 'Fully Paid' or 'Charged Off' for the risk model.
# 'Current' loans haven't finished yet, so we can't learn from them for default prediction.
df_filtered = df[df['loan_status'].isin(['Fully Paid', 'Charged Off'])].copy()

print(f"Filtered Data Shape: {df_filtered.shape}")

# 4. Create a Sample (Optional but Recommended for Speed)
# Let's take 100,000 random rows. This is plenty for a portfolio project.
# random_state=42 ensures we get the same random rows every time we run this.
df_sample = df_filtered.sample(n=100000, random_state=42)

# 5. Save the manageable file
output_file = '../01_Data/project_data.csv'
df_sample.to_csv(output_file, index=False)

print(f"Success! Saved sample data to {output_file}")
print("You can now open 'project_data.csv' in Excel or load it to SQL without crashing.")