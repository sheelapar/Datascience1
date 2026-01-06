import pandas as pd
from univariant import univariant


dataset = pd.read_csv('Placement.csv')

qual, quant = univariant.qualquan(dataset)
print("Qualitative Columns:", qual)
print("Quantitative Columns:", quant)
