"""
#create file
f= open("test.txt","w")
f.write("hello world")
f.close()
print("File created")

#read
f= open("test.txt","r")
constant=f.read()
print(constant)
f.close()

#append
f= open("test.txt","a")
f.write("\n new line entered")
f.close()
print("data added")
"""
f= open("students.txt","w")
f.write("name , marks")
f.write("\n riya , 60")
f.write("\n heer , 20")
f.write("\n jiya , 50")
f.write("\n ram , 100")
f.write("\n raghav , 90")
f.close()
print ("file created")


with open ("example.txt","w") as file:
    data=file.read()
    print(data)