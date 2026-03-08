import sys
import pandas as pd
print(f"Pipeline arguments: {sys.argv}")
month = int(sys.argv[1])
df = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
print(df.head())
print(f'hello pipeline, month = {month}')

