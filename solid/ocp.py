from abc import ABC, abstractmethod

class Discount(ABC):
    @abstractmethod
    def apply(self, amount): pass

class StudentDiscount(Discount):
    def apply(self, amount):
        return amount * 0.8  # 20% descuento

class VIPDiscount(Discount):
    def apply(self, amount):
        return amount * 0.7  # 30% descuento

class DiscountCalculator:
    def calculate(self, discount: Discount, amount):
        return discount.apply(amount)

# Uso
calc = DiscountCalculator()
student_total = calc.calculate(StudentDiscount(), 100)
print(f"Total con descuento estudiante: {student_total}")