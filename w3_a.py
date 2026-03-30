import matplotlib.pyplot as plot
k1=[3,4,5,2,7,6,8,8]
r1=[2,5,7,3,4,8,5,3]
k2=[4,5,6,3,8,3,5,6]
r2=[2,4,6,3,9,6,7,4]
plot.scatter(k1,r1,c="Black",linewidths=2,marker="s",edgecolor="Brown",s=100)
plot.scatter(k2,r2,c="Red",linewidths=2,marker="^",edgecolor="Black",s=100)
plot.xlabel("X-axis")
plot.ylabel("Y-axis")
plot.show()