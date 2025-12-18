class Calculator:
    def __init__(self, num1, num2):
        self.num1 = float(num1)
        self.num2 = float(num2)

    def add(self): # Сложение
        return self.num1 + self.num2

    def subtract(self): # Вычитание
        return self.num1 - self.num2

    def multiply(self): # Умножение
        return self.num1 * self.num2

    def divide(self): # Деление
        return self.num1 / self.num2


print("\nПримеры использования")

calc1 = Calculator(10, 2)
print(f"\nСложение: {calc1.add()}")
print(f"Вычитание: {calc1.subtract()}")
print(f"Умножение: {calc1.multiply()}")
print(f"Деление: {calc1.divide()}")

print("\nЧисла с плавающей точкой")

calc2 = Calculator(10.5, 2.5)
print(f"\nСложение: {calc2.add():.2f}")
print(f"Вычитание: {calc2.subtract():.2f}")
print(f"Сложение: {calc2.add():.2f}")
print(f"Деление: {calc2.divide():.2f}")