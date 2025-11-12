# 1. take a list of numbers and print a dict with each number as key and its square as value
nums = [1,2,3,4,5]
squares = {n: n*n for n in nums}
print(squares)

# 2. Ask for 5 numbers, store them in a list, and print the sum of only the odd numbers.
nmus = []
print("Enter 5 integers: ")
for _ in range(5):
    nums.append(int(input()))

odd_sum = sum(x for x in nums if x % 2 != 0)
print("sum of odd numbers: ", odd_sum)

#3. Reverse a list without using reverse() or slicing.
lst = [10, 20, 30, 40, 50]
i, j = 0, len(lst) - 1
while i < j:
    lst[i], lst[j] = lst[j], lst[i]
    i += 1
    j -= 1

print(lst)
# OR 
list = [1,2,3,4,5,6,7,8,9]
new_list = []
for i in list:
    new_list.insert(0,i)
print(new_list)

#4. Count how many digits are in a integer (without using len()).
n = int(input("Enter an integer: "))
n_abs = abs(n)

if n_abs == 0:
    digits = 1
else :
    digits = 0
    while n_abs > 0:
        n_abs //= 10
        digits += 1

print("Number of digits:", digits)

# 5. Write a program to swap two numbers without using a third variable 
a = int(input("a = "))
b = int(input("b = "))
a,b = b,a
print("After swap: a =", a, "b =", b)

# 6. Add a new key value  pair to the dictionary.
d = {"nmae": "Siddhi", "age": 20}
key = input("Enter key to add: ")
value = input("Enter value: ")
d[key] = value
print("Updated dict: ", d)

# 7. From a mixed list (numbers+strings), create two separate lists - one for numbers and one for strings.
mixed = [1, "hello", 3.14, "42", 7, "Siddhi"]
numbers = [x for x in mixed if isinstance(x, (int, float))]
strings = [x for x in mixed if isinstance(x, str)]

print("Numbers:", numbers)
print("Strings:", strings)
