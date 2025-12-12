import matplotlib.pyplot as plt
import numpy as np
rng= np.random.default_rng()

months= np.array(["jan","feb","mar","apr","may","jun","jul","aug","sept","oct","nov","dec"])
sales = np.array(rng.integers(low=100,high=999,size=12))

plt.plot(months,sales)
plt.title("monthly sales")
plt.xlabel("month")
plt.ylabel("sales")
plt.show()

plt.bar(months, sales)
plt.title("monthly sales")
plt.xlabel("month")
plt.ylabel("sales")
plt.show()

colors= ["gold", "lightblue", "lightgreen", "pink", "cyan", "yellow", "purple", "red", "black", "white", "brown", "orange"]

plt.pie(sales, labels=months, autopct="%1.1f%%", colors=colors)
plt.title("monthly sales")
plt.show()