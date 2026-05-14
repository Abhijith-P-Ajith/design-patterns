# Without Decorator — subclass explosion

class Coffee:
    def cost(self): return 5
    def desc(self): return "Coffee"

# Need every combination as a subclass
class CoffeeWithMilk(Coffee):
    def cost(self): return 6
    def desc(self): return "Coffee + Milk"

class CoffeeWithMilkAndSugar(Coffee):
    def cost(self): return 7
    def desc(self): return "Coffee + Milk + Sugar"

class CoffeeWithMilkAndSugarAndVanilla(Coffee):
    def cost(self): return 8
    def desc(self): return "Coffee + Milk + Sugar + Vanilla"

# 3 add-ons = 7 subclasses. 10 add-ons = 1023 subclasses. Impossible.