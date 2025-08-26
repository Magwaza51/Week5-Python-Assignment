# My own smartphone class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage   # private

    def show_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.__storage}GB")

    def use_storage(self, amount):
        if amount <= self.__storage:
            self.__storage -= amount
            print(f"{amount}GB used. Remaining: {self.__storage}GB")
        else:
            print("Not enough storage!")

# Inheritance: GamingPhone is a type of Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling):
        super().__init__(brand, model, storage)
        self.cooling = cooling

    # Overriding the method
    def show_info(self):
        print(f"Gaming Phone - {self.brand} {self.model}, {self._Smartphone__storage}GB, Cooling: {self.cooling}")

# Making objects
phone1 = Smartphone("Samsung", "Galaxy A25", 128)
phone2 = GamingPhone("ASUS", "ROG Phone 7", 512, "Liquid Cooling")

phone1.show_info()
phone2.show_info()
phone2.use_storage(100)
