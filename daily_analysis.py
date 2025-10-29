import pandas as pd

# Load the CSV file
file_path = '/Users/wajahatahmed/Downloads/67722a50-c009-4afd-bfd1-546f7cb1a0b2%2FExport-2d09acb1-e009-4f3e-9157-cd5ac39ee242/Time Table Management 1fc4fa0fd6a98026817dcd633a4ef8b9.csv'
df = pd.read_csv(file_path)

# Show the first few rows to understand the structure
ss=df.head()

print(ss)
