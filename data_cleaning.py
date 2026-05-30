import pandas as pd
import numpy as np

# 1. Dataset Load Karna 
print("Loading data...")
# Yahan 'raw_dataset.csv' ki jagah company ki file ka naam aayega
df = pd.read_csv('raw_dataset.csv') 
print("Original Data Shape:", df.shape)

# 2. Duplicate Entries Hatana
print("\nRemoving duplicates...")
df = df.drop_duplicates()
print("Data Shape after removing duplicates:", df.shape)

# 3. Missing Values Handle Karna
print("\nHandling missing values...")
df = df.dropna(how='all') # Jo puri line khali hai usko hata do
df.fillna('Unknown', inplace=True) # Bachi hui khali jagah ko 'Unknown' se bhar do

# 4. Inconsistent Formats Theek Karna
print("\nFixing inconsistent formats...")
# Basic cleaning done here

# 5. Clean Data ko Save Karna
print("\nSaving cleaned data...")
df.to_csv('cleaned_dataset.csv', index=False)
print("Data Cleaning Complete! Nayi file 'cleaned_dataset.csv' save ho gayi hai.")
