class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Number(10)
n2 = Number(20)

result = n1 + n2

print("First Number:", n1.value)
print("Second Number:", n2.value)
print("Sum:", result)