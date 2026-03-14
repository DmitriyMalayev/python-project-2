class Chai:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def sip(self):
        print(f"Sipping {self.name}")
    def add_sugar(self, amount):
        print(f"Adding {amount} sugar to {self.name}")
    def add_milk(self, amount):
        print(f"Adding {amount} milk to {self.name}")
    def add_tea(self, amount):
        print(f"Adding {amount} tea to {self.name}")
    def add_water(self, amount):
        print(f"Adding {amount} water to {self.name}")

def make_chai():
    return Chai("House Blend Chai", 5, 1)

dmitriy_chai = Chai(name="Dmitriy's Chai", price=10, quantity=1)
dmitriy_chai.sip()
dmitriy_chai.add_sugar(2)
dmitriy_chai.add_milk(1)
dmitriy_chai.add_tea(1)
dmitriy_chai.add_water(1)

print(dmitriy_chai.name)
print(dmitriy_chai.price)
print(dmitriy_chai.quantity)
