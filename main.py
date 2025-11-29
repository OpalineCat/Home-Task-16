try:
    a = int(input("ENter your age and we shall tel you if it's odd or even"))
    if (a % 2 == 0):
        print("Your age is an even number")
    else:
        print("Your age is odd")
except ValueError as d:
    print("The error is " , d)
except:
    print("Unknown error")
finally:
    print("This is the end of game")