products=["books","biro","sweets","tops","cornflakes","milk","milo", "bag"]
prices=[1000,200,500,3500,400,4500,3500,8000]
cart = []
totalPrice = 0
for i in range(len(products)):
    productAdded = (input("What product do you want to add to your cart?")).strip().lower()
    if productAdded == "done":
        break
    cart.append(productAdded)
    if productAdded in products:
        productIndex = products.index(productAdded)  
        print("-----------------------------------")
        print("Product Index is" + str(productIndex))
        print("-----------------------------------")
        productPrice = prices[productIndex]
        print("-----------------------------------")
        print("Product price is" + str(productPrice))
        print("-----------------------------------")
        totalPrice += productPrice
        print("-----------------------------------")
        print("total price is" + str(totalPrice))
        print("-----------------------------------")
    else:
        print(str(productAdded) + " not found in product list")

print(totalPrice)
print(cart)

if totalPrice>=10000:
    print(totalPrice-0.1)

else:
    print ("no discount")

