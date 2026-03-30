import pandas as pd
data={
    "countries":["a","b","c"],
    "capitals":["x","y","z"],
    "currency":["1,","2","3"]
}
db=pd.DataFrame(data)
print(db)