# classic FizzBuzz 1- 100

for n in range (1,101):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)

#Even/odd list sorter

numbers = [1,5,22,9,14,3,4,88,7]

evens = []
odds = []

for x in numbers :
    (evens if x % 2 == 0 else odds).append(x)

print("Evens: ", evens)
print("Odds: ", odds)

#vowel and consonent counter 

sentence = input("Enter a sentence : ")

vowels_set = set("aeiouAEIOU")
vowels = consonents = 0

for ch in sentence:
    if ch.isalpha():
        if ch in vowels_set:
            vowels += 1
        else:
            consonents += 1

print("Vowels    :", vowels)
print("Consonents :", consonents)

#simple guessing game (while loop)
secret_number = 7

while True:
    try:
        guess = int(input("Guess the number: "))
    except ValueError:
        print("Please enter a valid intiger.")
        continue

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Correct!")
        break

    # Prime number finder (2 to 50)
    import math

    for n in range(2, 51):
        is_prime = True
        limit = int(math.sqrt(n))
        for d in range(2, limit + 1):
            if n % d == 0:
                is_prime = False
                break
    if is_prime:
        print(n) 