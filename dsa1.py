fruit=['apple','banana','orange']

#append
fruit.append("orange")
print(fruit)

#insert
fruit.insert(1,"grapes")
print(fruit)


#remove
fruit.remove ("banana")
print("fruit")

#pop
fruit.pop()
print(fruit)

#length
print(len(fruit))
print(fruit.sort())#sort


#slicing

#squares
squares=[i*i for i in range (1,6)]
print(squares)

#even nums
even = [i for i in range(1,11) if i%2==0]
print(even)

#comprehension
number= [i for i in range(1,6)]
print(number)