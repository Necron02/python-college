import math
import matplotlib.pyplot as plt

# Function provided
def f(x):
    return math.sin(x) + 0.5 * math.sin(3*x) + 0.2 * math.sin(7*x)


# User input
x = float(input("Enter starting x: "))
step = float(input("Enter step size: "))


# Store path
path = [x]

while True:

    current = f(x)

    # Two neighbouring solutions
    left = x - step
    right = x + step

    left_value = f(left)
    right_value = f(right)

    print("\nCurrent x:", x)
    print("Current value:", current)
    print("Left:", left, "Value:", left_value)
    print("Right:", right, "Value:", right_value)

    # Find the best neighbour
    if left_value > current and left_value >= right_value:
        x = left

    elif right_value > current:
        x = right

    else:
        break

    path.append(x)


# Final result
print("\nLocal Maximum found!")
print("x =", x)
print("f(x) =", f(x))


# Plot the function
x_values = []
y_values = []

x_plot = -2 * math.pi

while x_plot <= 2 * math.pi:
    x_values.append(x_plot)
    y_values.append(f(x_plot))
    x_plot += 0.01


plt.plot(x_values, y_values, label="f(x)")
plt.plot(path, [f(x) for x in path], 'ro-', label="Hill Climbing Path")

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Hill Climbing")
plt.legend()
plt.grid()
plt.show()