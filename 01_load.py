import sys
import pandas as pd
import pandas.core.indexes

# pickle was saved with old pandas, which called this module pandas.indexes
sys.modules["pandas.indexes"] = pandas.core.indexes

df = pd.read_pickle("data/LSWMD.pkl")

print(len(df))
print(df.columns)
print(df.head())