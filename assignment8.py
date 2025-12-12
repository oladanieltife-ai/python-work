weather= input("what is the temperature today")
print (weather)
weather=int(weather)
if weather <15:
    print("cold")
elif (weather>=15) and (weather<30):
    print("warm")
elif weather>=30:
    print("hot")

creditScore=input("what is your risk level")
creditScore=int(creditScore)
if creditScore >=750:
    print ("low risk")
elif (creditScore< 600) and(creditScore<=749):
    print("medium risk")
elif creditScore <600:
    print("high risk")

sentimentScore=input("what is your score")
sentimentScore =int(sentimentScore)
if sentimentScore<0:
    print("negative")
elif sentimentScore==0:
    print ("neutral")
elif sentimentScore >0:
    print ("positive")

mean= 50
std= 10
value= float(input("enter value:"))
if value < mean - 2*std:
    print("low outlier")
if value > mean + 2*std:
    print("high outlier")
else:
    print("normal")

prob=input("what is the probability")
prob=int(prob)
if prob>= 0.9:
    print("confident prediction")
elif (prob >=0.6) and (prob <= 0.89):
    print("moderate confidence")
else:
    print("low confidence")




