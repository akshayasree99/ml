import matplotlib.pyplot as plot
import numpy as np

k=np.linspace(1,2,3)
q=np.linspace(9,6,7)
r=np.linspace(7,5,4)

plot.plot(k,k,label="K")
plot.plot(q,q,label="Q")
plot.plot(r,r,label="R")
plot.legend()
plot.show()