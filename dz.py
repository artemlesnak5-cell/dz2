#1
class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled

    def get_info(self):
        print(f"Цвет: {self.color}, Заполненность: {self.filled}")


class Rectangle(Shape):
    def __init__(self, color, filled, width, height):
        super().__init__(color, filled)
        self.width = width
        self.height = height

    def get_info(self):
        print(f"Цвет: {self.color}, Заполненность: {self.filled}, Ширина: {self.width}, Высота: {self.height}")

    def get_area(self):
        return self.width * self.height


if __name__ == "__main__":
    shape = Shape("красный", True)
    shape.get_info()

    rectangle = Rectangle("синий", False, 10, 20)
    rectangle.get_info()
    print(f"Площадь прямоугольника: {rectangle.get_area()}")
#2
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def login(self):
        print(f"Пользователь {self.username} вошёл")

    def get_permissions(self):
        return ["read"]


class Admin(User):
    def get_permissions(self):
        return ["read", "write", "delete"]

    def ban_user(self, user):
        print(f"Админ забанил {user.username}")


if __name__ == "__main__":
    user = User("Иван", "ivan@mail.ru")
    admin = Admin("Анна", "anna@mail.ru")

    user.login()
    admin.login()

    print(f"Права пользователя: {user.get_permissions()}")
    print(f"Права админа: {admin.get_permissions()}")

    admin.ban_user(user)
#3
class Device:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def get_info(self):
        return f"Бренд: {self.brand}, Модель: {self.model}, Цена: {self.price}"

    def turn_on(self):
        print("Устройство включено")


class Phone(Device):
    def __init__(self, brand, model, price, phone_number):
        super().__init__(brand, model, price)
        self.phone_number = phone_number

    def turn_on(self):
        print("Телефон включён")

    def call(self, number):
        print(f"Звонок на {number}")


class Smartphone(Phone):
    def __init__(self, brand, model, price, phone_number, os):
        super().__init__(brand, model, price, phone_number)
        self.os = os

    def turn_on(self):
        print(f"Смартфон включён с {self.os}")

    def install_app(self, app_name):
        print(f"Установлено приложение {app_name}")


if __name__ == "__main__":
    device = Device("Samsung", "Monitor", 15000)
    phone = Phone("Nokia", "3310", 3000, "+79991234567")
    smartphone = Smartphone("Apple", "iPhone 15", 80000, "+79876543210", "iOS 17")

    device.turn_on()
    phone.turn_on()
    smartphone.turn_on()

    phone.call("+79001234567")

    smartphone.install_app("Instagram")

    print(device.get_info())
    print(phone.get_info())
    print(smartphone.get_info())
