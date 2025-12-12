def greet(name):
    print("hello " + name ,"welcome to data science")

greet("Bolu")
greet("ola")
greet("seun")
greet("faith")
greet("ore")

def add_numbers(number1,number2):
    print(number1 + number2)
    return number1

add_numbers( 1,2)
add_numbers(20.5,31.4)

def show_grade(score):
    if score >= 70:
        return "A"
    elif score>= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 40:
        return "D"
    elif score >= 30:
        return "E"
    else:
        return "F"

grade= show_grade(54)
print("i made a " + grade + "grade")


def convert_to_celsius(temp):
    temp32=temp-32
    print(temp32)
    celsius= temp32* 5/9
    print("getting celsius")
    return celsius

celsius=  convert_to_celsius(87)
print(celsius)