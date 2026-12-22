print("Movies: 1. jan12 vidudala  2. Kaaka")
movie=input("Enter movie: ")
qty=int(input("Enter tickets: "))
print("1. Normal Rs.150  2. Premium Rs.250")
seat=int(input("Select seat: "))
if seat == 1:
    price = 150
else:
    price = 250

total = qty * price
print("Movie:", movie)
print("Total Amount =", total)