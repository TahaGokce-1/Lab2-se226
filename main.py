x = int(input("Please enter a positive integer greater than 9: "))

while x <= 9:
    x = int(input("Please enter a positive integer greater than 9: "))

steps = 0
print(x, end="")

while x >= 10:
    toplam = 0
    temp = x

    while temp > 0:
        toplam = toplam + temp % 10
        temp = temp // 10

    x = toplam
    steps = steps + 1
    print(" ->", x, end="")

print()
print("Final value:", x)
print("Total steps:", steps)

#---------------------------------- Task2

n = int(input("Please enter a number between 10 and 100: "))

while n < 10 or n > 100:
    n = int(input("Invalid input. Please enter a number between 10 and 100: "))

fizz = 0
buzz = 0
fizzbuzz = 0

for i in range(1, n+1):

    if i % 7 == 0:
        continue

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
        fizzbuzz = fizzbuzz + 1

    elif i % 3 == 0:
        print("Fizz")
        fizz = fizz + 1

    elif i % 5 == 0:
        print("Buzz")
        buzz = buzz + 1

    else:
        print(i)

print("--- Summary ---")
print("Fizz count :", fizz)
print("Buzz count :", buzz)
print("FizzBuzz count:", fizzbuzz)

#---------------------------------- Task3

n = int(input("Please enter a number between 3 and 9: "))

while n < 3 or n > 9:
    n = int(input("Please enter a number between 3 and 9: "))

for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end="")
    print()

for i in range(n-1, 0, -1):
    for j in range(1, i+1):
        print(j, end="")
    print()



