# on string 
text = "Python"

#positive slicing 
print(text[0:3])
print(text[2:])
print(text[:4])

#negative slicing 
print(text[-3:])
print(text[:-2])
print(text[-5:-2])

#ON LIST 

numbers = [10, 20, 30, 40, 50, 60]

#positive slicing 
print(numbers[1:4])
print(numbers[:3])
print(numbers[::2])

#negative slicing 
print(numbers[-3:])
print(numbers[:-2])
print(numbers[5:-2])

#ON TUPLE 

tup =('a', 'b', 'c', 'd', 'e')

#positive slicing 
print(tup[1:4])

#negative slicing 
print(tup[-4:-1])
print(tup[::-1])
