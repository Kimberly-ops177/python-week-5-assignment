# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Child class inheriting from Device


class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}...")

    def charge(self):
        print(f"🔋 Charging {self.device_info()}... Battery at {self.battery}%")


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 14", "128GB", 85)
    phone2 = Smartphone("Samsung", "Galaxy S23", "256GB", 60)

    phone1.call("+254712345678")
    phone2.charge()
