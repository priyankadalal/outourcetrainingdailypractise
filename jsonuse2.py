import requests
url="https://jsonplaceholder.typicode.com/users"

response= requests.get(url)
data= response.json()


#url="https://jsonplaceholder.typicode.com/users/1"
#print(f"Name : {data ['name']}")
#print(f"Email : {data ['email']}")
#print(f"City : {data ['address']['city']}")

#print (data)

for user in data:
    print(f"Name: {user['name']} - Email: {user['email']}")