# i = 1
# fact = 0

def factors(number):
    i = 2

    while number > 1:

        if number%i == 0:
            print(i)
            number = number // i 

        else:
            i += 1

num = int(input("Enter your number: "))
print("Prime factores are: ")
factors(num)


