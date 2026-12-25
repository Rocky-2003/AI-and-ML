'''
x = input("What is x?")
y = input("What is y?")

z = int(x)+int(y)
print(z)

# This is more efficient
x = int(input("What is x?"))
y = int(input("What is y?"))
print(x+y)
# this the above one is good to go and is more readable 

# Pro Level
print(int(input("What is X?"))+ int(input("What is Y?")))
'''
'''

x = float(input("What is x?"))
y = float(input("what is y?"))

z = round(x+y)
print(f"{z:,}")
'''

def main():
    x = int(input("what is x?"))
    print("x square is", square(x))


def square(n):
    return n*n


main()