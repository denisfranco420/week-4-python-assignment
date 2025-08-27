# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (Inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.__storage = storage  # Encapsulation (private)
        self.battery = battery

    # Encapsulated getter & setter for storage
    def get_storage(self):
        return self.__storage

    def upgrade_storage(self, extra_space):
        if extra_space > 0:
            self.__storage += extra_space
            print(f"Storage upgraded! New storage: {self.__storage} GB")
        else:
            print("Upgrade must be positive!")

    # Polymorphism (method overriding)
    def device_info(self):
        return f"Smartphone: {self.brand} {self.model}, Battery: {self.battery}%"

# Another Child Class
class Superphone(Smartphone):
    def __init__(self, brand, model, storage, battery, ai_chip):
        super().__init__(brand, model, storage, battery)
        self.ai_chip = ai_chip

    # Polymorphism: override device_info
    def device_info(self):
        return f"Superphone: {self.brand} {self.model}, AI Chip: {self.ai_chip}"

# ---- Usage ----
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 85)
phone2 = Superphone("Apple", "iPhone 15 Pro", 256, 90, "A17 Bionic")

print(phone1.device_info())     # Uses Smartphone’s version
print(phone2.device_info())     # Uses Superphone’s version

print("Current Storage:", phone1.get_storage())
phone1.upgrade_storage(64)      # Upgrade storage safely (encapsulation)
