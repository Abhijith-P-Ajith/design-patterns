# With Decorator — compose behaviour dynamically

class Coffee:
    def cost(self): return 5
    def desc(self): return "Coffee"

class MilkDecorator:
    def __init__(self, beverage):
        self._b = beverage
    def cost(self): return self._b.cost() + 1
    def desc(self): return self._b.desc() + " + Milk"

class SugarDecorator:
    def __init__(self, beverage):
        self._b = beverage
    def cost(self): return self._b.cost() + 0.5
    def desc(self): return self._b.desc() + " + Sugar"

class VanillaDecorator:
    def __init__(self, beverage):
        self._b = beverage
    def cost(self): return self._b.cost() + 1.5
    def desc(self): return self._b.desc() + " + Vanilla"

# Build any combination at runtime
drink = VanillaDecorator(SugarDecorator(MilkDecorator(Coffee())))
print(drink.desc())   # Coffee + Milk + Sugar + Vanilla
print(drink.cost())   # 8.0
# N add-ons = N classes total, not 2^N