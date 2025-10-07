def fibonacci(n):
    a, b = 0, 1
    sequence = []
    for i in range(n):        # замінили "_" на "i"
        sequence.append(a)
        a, b = b, a + b
    return sequence

n = int(input("Введіть кількість чисел Фібоначчі: "))
print(f"Перші {n} чисел Фібоначчі:", fibonacci(n))
