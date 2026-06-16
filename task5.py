a= input("user age: ")
try:
    if a<18:
        print("voting")
    else:
        print("can vote")
except:
    print("cant vote")

finally:
    print("thank you")