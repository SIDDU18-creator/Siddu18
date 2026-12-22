print("Movies:")
print("1. RCB 3Peat Namde - Rs.150")
print("2. Jersey - Rs.120")
print("3. Hi Nanna - Rs.100")
movie=int(input("Select movie (1-3):"))
qty=int(input("Enter ticket quantity:"))
print("Seat Categories:")
print("1. Regular - Rs.100")
print("2. Premium - Rs.200")
print("3. VIP - Rs.300")
seat=int(input("Select seat category (1-3):"))
if movie==1:
 movie_price=150
elif movie==2:
 movie_price=120
elif movie==3:
 movie_price=100
else:
 print("Invalid movie")
 exit()
if seat==1:
 seat_price=100
elif seat==2:
 seat_price=200
elif seat==3:
 seat_price=300
else:
 print("Invalid seat category")
 exit()
total=(movie_price+seat_price)*qty
print("Total Amount: Rs.",total)