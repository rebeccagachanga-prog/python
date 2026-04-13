# Variables
name = "Mary" # string
distance = 5.9 # float
age = 20 # integer
is_resident = True #boolean

print("Name:", name)
print("Distance:", distance)
print("Age:", age)
print("Resident:", is_resident)

# DATATYPES AND MANIPULATION
# List
estate=['Red Court','Ridgeville','OakRoad'] 
estate.append('BlueLake') # Adds to list
print("Estates:", estate) # prints list

estate.remove('Red Court') # Removes Red Court From List
print('New Estate:', estate) # Prints New Estate List With the changes.

resident={
    "Name": "Fred",
    "Estate": "Ridgeville",
    "House_No": 25
}
print(resident["Name"]) # Derives the name of the resident alone from the list.

# CONTROL FLOW
if age<18 :
    print("Minor")

elif age>18-35 :
    print("Youth")

else:
    print("Adult")

# LOOPS
for i in range(1,11): # for...
    print(i)

count=10

while count >=1 : # While...
    print(count)
    count -=1

# FUNCTION
def calculate_area(radius): # Function to calculate circle area.
    area = 3.14 * radius * radius
    return area

print(calculate_area(2)) # Prints the area of the circle depending on the radius entered.
print(calculate_area(14))

# OBJECT ORIENTED PROGRAMMING
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
         print(f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}")

car1 = Car("Toyota","Corolla",2021)
car2 = Car("BMW", "X5", 2025)

car1.display_info()
car2.display_info()

# MINI APPLICATION
# stored login details
stored_username = "admin"
stored_password = "23456"

# User Input
username = input("Enter Username: ")
password = input("Enter Password: ")

# Checks login details
if username == stored_username and password == stored_password:
    print("Login Successful") # credentials entered are correct
else:
    print("Login Failed") # credentials entered are wrong
