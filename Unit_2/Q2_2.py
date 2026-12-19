# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 2
# Question: 2.2

total_operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values, index=0):
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)

def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    elif values[mid] > target:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def discount(price, rate=10):
    discounted_price = price * (1 - rate / 100)
    return round(discounted_price, 2)

def record_operation():
    global total_operations
    local_increment = 1
    total_operations += local_increment
    print("Total operations:", total_operations)

while True:
    print("\n1. Fibonacci\n2. Factorial\n3. Recursive sum\n4. Binary search\n5. Data pipeline\n6. Exit")
    choice = input("Choice: ")
    if choice == "6":
        break
    try:
        if choice == "1":
            n = int(input("Number of terms (0-30): "))
            if not 0 <= n <= 30:
                raise ValueError("Enter 0 to 30.")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Enter a non-negative integer (0-500): "))
            if not 0 <= n <= 500:
                raise ValueError("Enter 0 to 500.")
            print(factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter numbers: ").split()))
            if len(values) > 500:
                raise ValueError("Enter at most 500 numbers.")
            print("Sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter numbers: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", values)
            print("Index:", binary_search(values, target, 0, len(values) - 1))
        elif choice == "5":
            values = list(map(int, input("Enter numbers: ").split()))
            clean = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            print("Cleaned:", clean)
            print("Even numbers:", evens)
            print("Squares:", list(map(lambda x: x ** 2, evens)))
            print("Default discount:", list(map(discount, clean)))
            print("20% discount:", list(map(lambda x: discount(price=x, rate=20), clean)))
        else:
            print("Invalid choice.")
            continue
    except ValueError as error:
        print("Error:", error)
    else:
        record_operation()
