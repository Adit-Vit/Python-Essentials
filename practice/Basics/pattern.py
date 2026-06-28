r = 5
#for upper triangle 
for i in range(1,r+1):
    print(' '*(r-i)+'*'*(2*i-1))
#for lower triangle
for i in range(r-1 , 0 ,-1):
    print(' '*(r-i)+'*'*(2*i-1))


row = 5
for i in range(1,row+1):
    for j in range(1,i+1):
        
        print(j, end='')
    for j in range(i-1 , 0 ,-1):
        
        print(j, end='')
    print()    
       
