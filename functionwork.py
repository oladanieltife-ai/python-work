def intro(name,age,className):
    print("my name is " + name, "I am " + str(age) + "years old " + "I am in " + className)

intro("bolu", 34,"jss1")

def numbers(number1,number2):
    # lesserNumber=(number1 > number2)
    if number1 > number2:
        print(number2)
        return number2
    else:
        print(number1)
        return number1

lesserNumber= numbers(16,54)
print ("the lesser value is: " + str(lesserNumber))



def numbers(number1,number2):
    greater_number=(number1 > number2)
    if number1 <  number2:
        print(number2)
        return number2
    else:
        print(number1)
        return number1

greater_number=numbers(18,54)
print ("the greater value is: " + str(greater_number))

def age_range(age):
    print("my name is bolu and i am " + age, "years old")

age_range("12")
age_range("23")
age_range("55")
age_range("120")
age_range("25")
age_range("45")
age_range("78")

def calculate_total(cart):
    total=0
    for item in cart:
        total+= item["price"] * item["quantity"]
        return total







