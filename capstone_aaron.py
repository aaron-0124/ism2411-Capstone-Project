"""
ISM2411 Capstone - Small-Business Loan Portfolio
Author: Aaron Nguyen
Date:

Business Questions:
 1.
 2.
 3.

AI Disclosure: AI used to look up pandas and matloblib syntax
"""
import pandas as pd 

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)
print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

# Observations: Looking at the data, I see that Loan amount and profit are strings rather than floats, 
# this makes it hard for pandas to calculate and analyze totals later on. 
# I'll convert them into floats and get rid of the commas, periods, and dollars signs. 
# I also see that there is missing info. Application date has 30 missing values, region has 128
# and credit score has 91. After looking at duplicate datas there are 40 in total so I would drop those as well.
# The are inconsistencies in date formats as well some dates are even unknown. Industries format is also inconsistent. 
# Some are all caps, arent capitaized at all, and even spelt incorrectly.

# ── 2. CLEAN ──────────────────────────────────────────────────


# ── 3. DERIVED COLUMNS ────────────────────────────────────────


# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────


# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────


# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
