movies=["ginger","the herd","to be a friend","sugar rush","harry potter"]
prices=[5000,3500,6500,2500,1700]
ticket=[]
totalPrice=0
for i in range(len(movies)):
    viewersChoice=(input("what movie do you want to watch"))
    if viewersChoice=="done":
        break
    ticket.append(viewersChoice)
    if viewersChoice in movies:
       movieIndex= movies.index(viewersChoice)
       print("movie index is" + str(movieIndex))
       moviePrice= prices[movieIndex]
       moviePrice+= totalPrice
       print(moviePrice)



