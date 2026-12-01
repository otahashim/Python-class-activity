userData = []

name = input("Enter name: ")

while name != "exit":
    age = int(input("Enter age: "))
    userData.append([name, age])
    name = input("Enter name: ")

for person in userData:
    print(person[0], person[1])

def count_users(userData):
    print("Total users:", len(userData))

count_users(userData)
