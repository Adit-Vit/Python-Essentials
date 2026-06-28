'''#Reg no. 25MIM10122
days = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
number = (1,2,3,4,5,6,7,8,9,0)
chars = ("a","b","c","d","e")
a = len(days)
print(a)
print(days)
print(number)   
print(chars)
days.append('month')#adds value at the end of the tuple
number.remove(5)
chars.insert(2,"z")#adds value at a specified index
print(days)
print(number)
print(chars)
#As toouples are immutable they cannot be changed once created so no insert,remove or append
'''
month1 = 'january', 'february', 'march', 'april', 'may', 'june'
month2 = 'july', 'august', 'september', 'october', 'november', 'december'
all_months = month1 + month2
print(all_months)
"""a = cmp(month1 , month2)"""
b = len(all_months)
c  = max(all_months)
d = tuple(all_months)
e = min(all_months)
print(b)
print(c)
print(d)
print(e)