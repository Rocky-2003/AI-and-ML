'''x = int(input("what is x? "))

if x % 2 == 0:
    print("Yes, it is a Even No.")
else:
    print("No it not a even No.")'''


#the above one simple way next is using main fuction
def main():
    x = int(input("What is X? "))
    if is_Even(x):
      print("Even")
    else:
      print("odd")


#this function belowe is simple but there is anothe way to make is more shorter and readable
# def is_Even(n):
#     if n % 2 == 0:
#       return True
#     else:
#       return False

# def is_Even(n):
#   return True if n % 2 == 0 else False


def is_Even(n):
  return n % 2 == 0


main()
