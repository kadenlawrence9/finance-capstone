import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the finance dataset
df = pd.read_csv("data/capstone_finance.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Clean currency columns
df["Loan Amount"] = (
    df["Loan Amount"]
    .replace(r"[$,]", "", regex=True)
    .astype(float)
)

df["Profit"] = (
    df["Profit"]
    .replace(r"[$,]", "", regex=True)
    .astype(float)
)

# Clean industry names
df["Industry"] = df["Industry"].str.strip().str.title()

# Clean region names
df["Region"] = df["Region"].str.strip().str.title()

# Convert application dates
df["Application Date"] = pd.to_datetime(
    df["Application Date"], errors="coerce"
)

# Display cleaned data information
df.info()
print(df.head())

# Check missing values
print(df.isnull().sum())
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

# Question 1: Loan status
print("\nLoan Status")
print(df["Loan Status"].value_counts())

# Question 2: Loans by industry
print("\nLoans by Industry")
df["Industry"] = df["Industry"].str.strip().str.title()

df["Industry"] = df["Industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})
print(df["Industry"].value_counts())
# Question 3: Average profit by loan status
print("\nAverage Profit")
print(df.groupby("Loan Status")["Profit"].mean())
# Create charts folder
os.makedirs("charts", exist_ok=True)

# Chart 1: Loan Status
df["Loan Status"].value_counts().plot(kind="bar")
plt.title("Loan Status")
plt.xlabel("Status")
plt.ylabel("Number of Loans")
plt.tight_layout()
plt.savefig("charts/loan_status.png")
plt.close()

# Chart 2: Loans by Industry
df["Industry"].value_counts().plot(kind="bar")
plt.title("Loans by Industry")
plt.xlabel("Industry")
plt.ylabel("Number of Loans")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/loans_by_industry.png")
plt.close()

# Chart 3: Average Profit
df.groupby("Loan Status")["Profit"].mean().plot(kind="bar")
plt.title("Average Profit by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Average Profit ($)")
plt.tight_layout()
plt.savefig("charts/average_profit.png")
plt.close()

print("Charts saved successfully!")