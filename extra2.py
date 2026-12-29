s1 = int(input("Enter 1st Side length:"))
s2 = int(input("Enter 2nd Side length:"))
s3 = int(input("Enter 3rd Side length:"))

l = [s1,s2,s3]
h = max(l)
l.remove(h)
b = l[0]
a = l[1]

if ((h*h) == ((b**2)+(a**2))):
    print("It is a Right Angled Triangle")
else:
    print("It is not a Right Angled Triangle")