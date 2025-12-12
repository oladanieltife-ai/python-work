# name=input("what is your name")
# password=int (input ("what is your password"))
# print(name)
# print(password)
# if name == "admin" and password == 1234:
#     print("login successful")
# else:
#     print("invalid credentials")

sales= int(input("what is the total sales"))
if sales >= 1000000:
    commissionRate= 0.1
elif 500000 < sales < 1000000:
    commissionRate= 0.07
else:
    commissionRate= 0.04
print(sales)
print(commissionRate)
print(sales*commissionRate)
sales="target archived" if sales >=500000 else "keep pushing"
print(sales)


