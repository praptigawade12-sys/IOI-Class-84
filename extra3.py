#50. Create a ticket pricing system based on age.

age = int(input("Enter your Age:"))

if age < 5:
    print("Passenger travels for FREE !")
elif age < 18:
    print("Passenger travels with 50% cut ticket")
elif age > 60:
    print("Passenger travels with 30% cut ticket")
else:
    print("Passenger travels with full fare ticket")