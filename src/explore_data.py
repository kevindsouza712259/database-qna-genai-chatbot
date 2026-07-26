import pandas as pd

# Load dataset
df = pd.read_csv("data/Data_Chatbot.csv")

print("=" * 60)
print("Dataset Loaded Successfully")
print("=" * 60)

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst Five Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nInvoice Years")
print(df["InvoiceYear"].value_counts().sort_index())

print("\nSpend Event Types")
print(df["SpendEventFlag"].value_counts())

print("\nInfo:")
print(df.info())