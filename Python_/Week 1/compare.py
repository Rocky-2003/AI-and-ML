x = int(input("what is X?"))
y = int(input("what is Y?"))



# this is simple  and every statement execute no matter if answer is in first statement
if x > y:
    print("x is grater than y")
if x < y:
    print("y is greatr tha x")
if x ==y:
    print("x is equal to y")


# this good and bette that abover one because it will stop once the we get the answer means now waste of time on other statements 
if x > y:
    print("x is greater tha y")
elif x<y:
    print("x is smaller than y")
elif x==y:
    print("x is equal to y")




#here we changed the last statement because if some value x is not bigger and small than y then it's equal to y
if x > y:
    print("x is greater tha y")
elif x<y:
    print("x is smaller than y")
else:
    print("x is equal to y")
