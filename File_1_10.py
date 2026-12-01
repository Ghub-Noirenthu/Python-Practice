# print the numbers 1 to 10, then only the even ones

#this will print only 1 - 10.
for i in range(1, 11):
    print(i)
print(" ")

# now for here. i need to print 2, 4, 6, 8, 10.
for i in range(1, 11):
    if i % 2 == 0:
        print(i)
print(" ")

# Print only the odd numbers from 1 to 10.
for i in range(1, 11):
    if i % 2 == 1:
        print(i)
print(" ")

# Print only the multiples of 3 up to 30.
for i in range(3, 31):
    if i % 3 == 0:
        print(i)
print(" ")

# Print the evens without using if at all. Hint: look up the third argument of range() and guess what it does before testing it.
# third argument? in? 3rd number in range?
# solved it. 3rd parameter apperently just chunks it down to what ever i want.
for i in range(0, 10, 2):
    print(i)
