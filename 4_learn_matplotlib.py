import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10, 15, 40, 30, 50]

print("Plotting Grafik:")
plt.plot(x,y)
plt.show()

print("Plotting Grafik Bar:")
plt.bar(["A","B","C","D","E"], [10,15,40,30,50])
plt.show()