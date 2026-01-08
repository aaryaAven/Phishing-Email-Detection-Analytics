import pandas as pd

# Extract
df = pd.read_csv("data/raw_emails.csv")

# Transform
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Feature validation
df = df[df['num_words'] > 0]

# Load
df.to_csv("data/cleaned_emails.csv", index=False)

print("ETL pipeline completed successfully")
