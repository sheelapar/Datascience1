# Data Science: Qualitative and Quantitative Analysis


import pandas as pd
from univariant import univariant

dataset = pd.read_csv('Placement.csv')
qual, quan = univariant.qualquan(dataset)

print("Qualitative Columns:", qual)
print("Quantitative Columns:", quan)
