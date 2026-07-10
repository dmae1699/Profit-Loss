#Write to check if a person is buying oranges at 100 rs 
# and later selling it 1at 120 rs. Find that he has 
# profit or loss?

initial_price = int(input("Enter price when bought: "))
sold_price = int(input("Enter price when sold: "))

if sold_price>initial_price:
    print("Congrats you made a profit!")
else:
    print("You made a loss.")
