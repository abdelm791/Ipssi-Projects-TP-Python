n = 1500 
m = 2700
results = []
for i in range(n + 1,m + 1):
    if i%7 == 0 and i%5 == 0:
        results.append(str(i))
print (",".join(results))