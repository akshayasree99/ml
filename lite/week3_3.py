import pandas as pd
data = {
      'countries': ['India', 'USA', 'China', 'Japan'],
      'capitals': ['New Delhi', 'Washington D.C.', 'Beijing', 'Tokyo'],
      'currency': ['INR', 'USD', 'Yuan', 'Yen']
}
df = pd.DataFrame(data)
print(df)
