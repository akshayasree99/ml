import statistics as stats
data = {8,9,9,2,8,12, 12,14,16,18}
mean=stats.mean(data)
median = stats.median(data)
mode = stats.mode(data)
variance=stats.variance(data)
std_deviation = stats.stdev(data)
print("Mean:", mean)
print("Median:", median)    
print("Mode:", mode)
print("Variance (Sample):", variance)
print("Standard Deviation (Sample):", std_deviation)