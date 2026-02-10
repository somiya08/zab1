numbers=[98,67,45,66,34,22]
even=0
odd=0
for n in numbers:
    if n % 2==0: 
        even +=1
    else:
        odd +=1
print("Even numbers counts:",even)
print("Odd numbers counts:",odd)
     