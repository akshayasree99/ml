import matplotlib.pyplot as plot
import numpy as nup
k=nup.linspace(0,10,100)
r=nup.linspace(30,40,100)
q=nup.linspace(50,60,100)
plot.plot(k,k,label='k')
plot.plot(r,r,label='r')
plot.plot(q,q,label='q')
plot.legend()
plot.show()