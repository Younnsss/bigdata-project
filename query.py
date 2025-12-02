import pandas as pd

# Load the CSV file
data = pd.read_csv('medical_insurance.csv')

# Find the row with person ID 34567 and extract the annual-medical_cost
result = data.loc[data['person_id'] == 72959, 'annual_medical_cost'].values[0]

# Print the result
print(result)
