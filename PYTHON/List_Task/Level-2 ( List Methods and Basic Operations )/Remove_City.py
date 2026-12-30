cities=["Rajahmundry","Kakinada","Vizag","Benguluru","Dehli"]
print("Before removing a city:")
print(cities)
city=input("Enter city name to remove: ")
print("Checking whether ",city," exists or not:")
check=city in cities
if check==True:
    print("Removing ",city,"Successfully")
    cities.remove(city)
else:
    print("Oops.... Its is not exist..!!!!!")