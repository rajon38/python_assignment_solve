def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return "Not a FizzBuzz number"
number = int(input("Enter a number: "))
result = fizz_buzz(number)
print(result)