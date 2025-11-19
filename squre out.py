z=[]
even=[]
odd=[]

for i in range(1,10):
    x=i*i
    z.append(x)
    if x%2==0:
        even.append(x)


else:
    odd.append(x)

    print("element of the given range", z)
    print("even number of the list are",even)
    print("odd number of the list are",odd)