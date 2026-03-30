import numpy as np
import math
import scipy.stats as st
import statistics as sts

data=[1,2,3,4,5,6]
sr=math.sqrt(4)
m1=sts.mean(data)
arr=np.array([1,2,3,4,5])
m2=np.mean(arr)
z=st.zscore(data)
print("square root: ",sr)
print("Mean using stats: ",m1)
print("Mean using np: ",m2)
print("zscore: ",z)