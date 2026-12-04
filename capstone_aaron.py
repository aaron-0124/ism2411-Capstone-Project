"""
ISM2411 Capstone - Small-Business Loan Portfolio
Author: Aaron Nguyen
Date:

Business Questions:
 1. Which industry has the highest average loan amount, and what is the average profit for that industry?
 2. How does the interest rate of a loan relate to its default rate?
 3. Which region brings in the most total profit for the bank?

AI Disclosure: AI used to look up pandas and matloblib syntax
"""
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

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

# Made the column names consistent so that they are easier to work with.
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Changing missing data in regions to Unidentified.
# Reason: So that we don't lose important info
# by dropping the entire row because a value is missing.
df["region"] = df["region"].fillna("Unidentified")

# Changing application dates into one consistent format.
# Reason: Easier for analysis.
df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce", format="mixed")

# Removing dollar signs and commas from loan_amounts and profits to make it a float.
# Reason: Better for calculations and analysis.
df["loan_amount"] = df["loan_amount"].str.replace("$", "", regex=False)
df["loan_amount"] = df["loan_amount"].str.replace(",", "", regex=False).astype(float)

df["profit"] = df["profit"].str.replace("$", "", regex=False)
df["profit"] = df["profit"].str.replace(",", "", regex=False).astype(float)

# Remove 9999 from employees because its most likely a placeholder.
df = df[df["employees"] != 9999]

# Fill missing credit scores with the median credit.
df["credit_score"] = df["credit_score"].fillna(df["credit_score"].median())

# Fixing mispelling, capitalization, and formatting in the industry column.
df["industry"] = df["industry"].str.strip().str.title()
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurant",
    "Restaurants": "Restaurant",
    "Constrction": "Construction",
})

# Removing duplicates from the dataset so that when analyzed they don't appear more than once. 
df = df.drop_duplicates()

# ── 3. DERIVED COLUMNS ────────────────────────────────────────

# Calculate the profit margin as a percentage from the original loan amount.
df["profit_percentage"] = (df["profit"] / df["loan_amount"]) * 100

# Finding the loans that have defaulted to find the default rate.
df["is_default"] = (df["loan_status"] == "Default").astype(int)

# Grouping interest rates into ranges to compare the rate of defaulted loans.
df["interest_range"] = pd.cut(df["interest_rate"], 
    bins=[6, 9, 12, 15, 18], 
    labels=["6-9%", "9-12%", "12-15%", "15-18%"], 
    include_lowest=True
)

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────

print ("\nDescriptive stats (clean):")
print(df.describe())
print("\nProfit by region:")
print(df.groupby("region")["profit"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────


# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────


# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────


# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
