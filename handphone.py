class Handphone:
    # instance
    def __init__(self, brand):
        self.brand = brand
        self.is_active = False

    # method
    def turn_on(self):
        self.is_active = True
        print(f"Handphone {self.brand} is turned on!")
    
    def turn_off(self):
        self.is_active = False
        print(f"Handphone {self.brand} is turned off!")





        



oppo = Handphone("Oppo")
samsung = Handphone("Samsung")

print(f"Oppo: {oppo.is_active}")
print(f"Samsung: {samsung.is_active}")

oppo.turn_on()
print("----------------")

print(f"Oppo: {oppo.is_active}")
print(f"Samsung: {samsung.is_active}")