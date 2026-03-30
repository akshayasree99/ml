import matplotlib.pyplot as plot
k_1=[8,4,6,3,5,10,13,16,12,21]
r_1=[11,6,13,15,17,5,3,2,8,19]
k_2=[7,14,9,12,4,6,11,10,5,8]
r_2=[13,9,15,11,6,8,12,10,4,7]
plot.scatter(k_1,r_1,color='red',linewidths=2,edgecolors='black',s=50)
plot.scatter(k_2,r_2,color='blue',linewidths=2,edgecolors='black',s=50)
plot.xlabel("X-axis")
plot.ylabel("Y-axis")
print("Scatter Plot")
plot.show()



