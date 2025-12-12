sales= [1200,2500,3100,2800,5000,4800,5200,6100,7200,6900,8500,9100]
months= ["jan","feb","mar","apr","may","jun","jul","aug","sep", "oct","nov","dec"]
print(months)
print(months[0])
print (months[1])
print (months[2])
print(months[-3])
print(months[-2])
print(months[-1])

print(sales[2])
print(sales[7])
months.append("next year")
print(months)
sales.append(9800)
print(sales)
av = sum (sales) / 12
print (av)
max= max(sales)
print (max)
min = min(sales)
print(min)