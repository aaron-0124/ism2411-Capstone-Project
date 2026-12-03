import pandas as pd 

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("data/capstone_finance.csv")
print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.head().to_string())
print(df.duplicated().sum())
print(df.duplicated().sum())
print(df["Industry"].unique())
print(df["Region"].unique())
print(df["Loan Status"].unique())
print(df.describe())

# Observations: Looking at the data, I see that Loan amount and profit are strings rather than floats, 
# this makes it hard for pandas to calculate and analyze totals later on. 
# I'll convert them into floats and get rid of the commas, periods, and dollars signs. 
# I also see that there is missing info. Application date has 30 missing values, region has 128
# and credit score has 91. After looking at duplicate datas there are 40 in total so I would drop those as well.
# The are inconsistencies in date formats as well some dates are even unknown. Industries format is also inconsistent. 
# Some are all caps, arent capitaized at all, and even spelt incorrectly.
