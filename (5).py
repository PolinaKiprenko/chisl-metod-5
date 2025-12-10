import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 3, 5, 7, 9, 11, 13, 15, 17])
y = np.array([0.99, 0.83, 0.45, 0.39, 0.23, 0.14, 0.09, 0.03, 0.01])

n = len(x)

sum_x = np.sum(x)
sum_y = np.sum(y)
sum_xy = np.sum(x * y)
sum_x2 = np.sum(x * x)

a1 = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x**2)
a0 = (sum_y - a1 * sum_x) / n

print("Резултати лінійної регресії ")
print(f"a0 = {a0}")
print(f"a1 = {a1}")
print(f"Рівняння: y = {a0:.5f} + ({a1:.5f}) * x")

with open("results.txt", "w", encoding="utf-8") as f:
    f.write("Результати лінійної регресії\n")
    f.write(f"a0 = {a0}\n")
    f.write(f"a1 = {a1}\n")
    f.write(f"Рівняння: y = {a0:.5f} + ({a1:.5f}) * x\n")

print("\nРезультати збережено у файл results.txt")

y_pred = a0 + a1 * x

plt.plot(x, y, 'o', label='Вихідні дані')
plt.plot(x, y_pred, label='Лінія регресії')
plt.xlabel("x")
plt.ylabel("y")
plt.title("Лінійна регресія")
plt.legend()
plt.grid(True)
plt.show()
