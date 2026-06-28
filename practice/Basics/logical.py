print(2>3 or 3>2) # or is like ||

print(2>3 and 3>2) # and is like &&

print(not 2>3) # not is like !

age = 17

if age > 18:
    print("You are an adult")
    print("you can vote")
elif age<18 and age>3:
    print("you are in  school")
else:
    print("you are a kid")
    print("you cannot vote")

# In range it takes numbers from 0 to n-1
n = range(10) # 0,1,2,3,4,5,6,7,8,9
print(n)