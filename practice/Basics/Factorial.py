def fac_cgh(n):
    fact = 1 
    for i in range(1 , n+1):
        fact = fact*i
    print(fact)

fac_cgh(5)       
      
# code to find nPr = n!/(n-r)!
x = 5
f=1
for i in range(1,x+1):
    f=f*i
print(f)          
p=2
r = x-p
c = 1
for i in range(1,r+1):
    c=c*i
print(c)
y = f/c
print(y)