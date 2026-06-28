students = ["ram","shyam","kishan","radha","radhika"]
# how for loop works
# for + variable + in + list/range
for student in students:
    if student == "radha":
        break # it will break the loop 
    # nothing will print after radha not even radha
    print(student)


a = [1,2,3,4,5]
for i  in a:
    if i==3 :
        continue # it will skip the value 3
    # it will print everything except given value 
    print(i)
  