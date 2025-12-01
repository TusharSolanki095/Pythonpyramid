k=1
n=2
for i in range(5,0,-1):
    for j in range(1,i+1,1):
        print(k,end="")
        k+=2
    k=1+n
    n+=2
   
    print("")