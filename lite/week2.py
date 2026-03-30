import math
import numpy as np
import scipy.stats as st
import statistics as stats

sq_rt=math.sqrt(225)
print("sqaure root of 25 is :",sq_rt)

data=[10,20,15,5,25]
mean=stats.mean(data)
print("Mean using statistics is :",mean)

arr=np.array([1,2,3,4,5])
mean_np=np.mean(arr)
print("Mean using numpy :",mean_np)

z_score=st.zscore(data)
print("Z-score of data is:", z_score)

variance=stats.variance(data)
std_deviation=stats.stdev(data)