# checking palindrome number

x = int(input("enter a number : "))
original = x
rev = 0

while x > 0:
    digit = x % 10
    rev = rev * 10 + digit 
    x = x // 10

if rev == original:
    print("palindrome")
else:
    print("not palindrome")

# creating a list from 100 to 1 

numbers = []
for i in range(100, 1-1, -1):
    numbers.append(i)

print(numbers)

# loop through dictionary and store keys ans values in separarte lists 

x = {'a': 34, 'b':32, 'c': 39}

keys_list = []
values_list = []

for k, v in x.items():
    keys_list.append(k)
    values_list.append(v)

print(keys_list)
print(values_list)

# printing elements that appear more than once in a list 

lst = [2,3,4,2,5,3,6,3]
for i in lst :
    if lst.count(i) > 1:
       print(i)

# pyramid pattern

rows = 4 
star = 1

for i in range(rows):
    print("*" * star)
    star+= 2

# calculating how many times "a" appears in "taramasalata"

word = "taramasalata"
count = 0

for ch in word:
    if ch == 'a':
        count += 1 

print("count of 'a': ", count)

# printing prime numbers from 1 to 50 

for num in range(2, 51):
    prime = True 
    for i in range(2, num):
        if num % i == 0:
            prime = False 
            break 
        if prime:
            print(num)
