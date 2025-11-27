import pandas as pd
import numpy as np

np.random.seed(42)

df = pd.read_csv('dataset.csv')

medicines = ['Aspirin', 'Amoxicillin', 'Metformin', 'Lisinopril', 'Atorvastatin', 'Ibuprofen', 'Omeprazole', 'Ciprofloxacin']

df['Medicine_Used'] = np.random.choice(medicines, len(df))
df['Medicine_Stock_Units'] = np.random.randint(50, 500, len(df))
df['Blood_Units_Required'] = np.random.randint(0, 5, len(df))

df.to_csv('dataset.csv', index=False)
print('Dataset updated successfully with medicine and blood columns!')
print('Total rows:', len(df))
print('Columns:', list(df.columns))
