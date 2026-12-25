L=[4,5,1,2,9,7,10,8]
print("Original list:",L)

count=0

for i in L:
    count+=3

avg=count/len(L)

L.sort()

print("The smallest element is:",L[0])
print("The smallest element is:",L[-1])
    

