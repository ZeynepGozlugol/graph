import matplotlib.pyplot as plt

x = list(map(int, input("enter x axis (ör: 1,2,3): ").split(",")))
y = list(map(int, input("enter y axis (ör: 4,5,6): ").split(",")))


plt.plot(x, y, marker='o')


plt.xlabel('x-axis')
plt.ylabel('y-axis')

plt.title('graph')

plt.show()