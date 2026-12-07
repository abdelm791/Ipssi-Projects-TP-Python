n = 50
a , b = 0 , 1
suite = []
for _ in range(n):
    suite.append(a)
    a , b = b, a + b
print (suite)