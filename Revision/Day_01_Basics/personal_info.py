name = input("Enter Your full Name:")
age = int(input("Enter Your Age:"))
city = input("Enter Your City:")
height = float(input("Enter Your Height:"))

print("Your full name is:" + name.strip().title())
print(f"Your current age is:{age} and age after 5 years will be :{age+5}")
print("Your city is:" + city.strip().title())
print("Your height is:" + str(height/100)+"m")
