import pandas as pd
import numpy as np

# Load and explore business data
business = pd.read_csv('business.csv')
print('=== BUSINESS DATA ===')
print(f'Shape: {business.shape}')
print(f'Columns: {list(business.columns)}')
print(f'Date range: {business["date"].min()} to {business["date"].max()}')
print('\nFirst few rows:')
print(business.head())
print('\nData types:')
print(business.dtypes)
print('\nMissing values:')
print(business.isnull().sum())

print('\n' + '='*50 + '\n')

# Load and explore Facebook data
facebook = pd.read_csv('Facebook.csv')
print('=== FACEBOOK DATA ===')
print(f'Shape: {facebook.shape}')
print(f'Columns: {list(facebook.columns)}')
print(f'Date range: {facebook["date"].min()} to {facebook["date"].max()}')
print(f'Unique tactics: {facebook["tactic"].unique()}')
print(f'Unique states: {facebook["state"].unique()}')
print(f'Unique campaigns: {facebook["campaign"].unique()}')
print('\nData types:')
print(facebook.dtypes)
print('\nMissing values:')
print(facebook.isnull().sum())

print('\n' + '='*50 + '\n')

# Load and explore Google data
google = pd.read_csv('Google.csv')
print('=== GOOGLE DATA ===')
print(f'Shape: {google.shape}')
print(f'Columns: {list(google.columns)}')
print(f'Date range: {google["date"].min()} to {google["date"].max()}')
print(f'Unique tactics: {google["tactic"].unique()}')
print(f'Unique states: {google["state"].unique()}')
print(f'Unique campaigns: {google["campaign"].unique()}')
print('\nData types:')
print(google.dtypes)
print('\nMissing values:')
print(google.isnull().sum())

print('\n' + '='*50 + '\n')

# Load and explore TikTok data
tiktok = pd.read_csv('TikTok.csv')
print('=== TIKTOK DATA ===')
print(f'Shape: {tiktok.shape}')
print(f'Columns: {list(tiktok.columns)}')
print(f'Date range: {tiktok["date"].min()} to {tiktok["date"].max()}')
print(f'Unique tactics: {tiktok["tactic"].unique()}')
print(f'Unique states: {tiktok["state"].unique()}')
print(f'Unique campaigns: {tiktok["campaign"].unique()}')
print('\nData types:')
print(tiktok.dtypes)
print('\nMissing values:')
print(tiktok.isnull().sum())
