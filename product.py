class Product:

    def __init__(self, product_id, name, category, price, quantity):
        self.__product_id = product_id
        self.__name = name
        self.__category = category
        self.__price = price
        self.__quantity = quantity

    def get_product_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__category

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def set_name(self, name):
        self.__name = name

    def set_category(self, category):
        self.__category = category

    def set_price(self, price):
        if price > 0:
            self.__price = price
            return True
        return False

    def set_quantity(self, quantity):
        if quantity >= 0:
            self.__quantity = quantity
            return True
        return False

    def display(self):
        print("-" * 40)
        print(f"Product ID : {self.__product_id}")
        print(f"Name       : {self.__name}")
        print(f"Category   : {self.__category}")
        print(f"Price      : ₹{self.__price:.2f}")
        print(f"Quantity   : {self.__quantity}")
        print("-" * 40)