name = input("Enter Your full Name:")
age = int(input("Enter Your Age:"))
city = input("Enter Your City:")
height = int(input("Enter Your Height:"))

print("Your full name is:" + name.strip().title())
print("Your age after 5 yrs is :" + str(age+5))
print("Your city is:" + city.strip().title())
print("Your height is:" + str(height)+"cm")
