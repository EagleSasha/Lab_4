class TrafficEventArgs:
    def __init__(self, user, used, limit):
        self.user = user
        self.used = used
        self.limit = limit


class InternetService:
    def __init__(self, user, tariff, limit, balance):
        self.user = user
        self.tariff = tariff
        self.limit = limit
        self.balance = balance
        self.traffic_used = 0
        self.on_traffic_exceeded = None  # подія

    def add_traffic(self, amount):
        """Додавання використаного трафіку"""
        self.traffic_used += amount
        print(f"{self.user} використав {amount} ГБ. Всього: {self.traffic_used} ГБ.")
        if self.traffic_used > self.limit and self.on_traffic_exceeded:
            event = TrafficEventArgs(self.user, self.traffic_used, self.limit)
            self.on_traffic_exceeded(event)

    def recharge(self, amount):
        """Поповнення балансу"""
        self.balance += amount
        print(f"{self.user} поповнив рахунок на {amount} грн. Баланс: {self.balance} грн.")

    def show_info(self):
        print(f"Користувач: {self.user}, Тариф: {self.tariff}, Ліміт: {self.limit} ГБ, "
              f"Використано: {self.traffic_used} ГБ, Баланс: {self.balance} грн.")


def compare_arrays(arr1, arr2, callback):
    """Імітація делегата: callback - функція для порівняння"""
    if len(arr1) != len(arr2):
        print("Масиви мають різну довжину!")
        return
    result = [callback(a, b) for a, b in zip(arr1, arr2)]
    print("Результати порівняння:", result)


def handle_traffic_exceeded(event_args):
    print(f"⚠️ Увага! Користувач {event_args.user} перевищив ліміт "
          f"({event_args.used} ГБ > {event_args.limit} ГБ).")


if __name__ == "__main__":
    print("=== Демонстрація подій та делегатів ===")

    service = InternetService("Антон", "Premium", 50, 200)
    service.on_traffic_exceeded = handle_traffic_exceeded

    service.show_info()
    service.add_traffic(30)
    service.add_traffic(25)
    service.recharge(100)
    service.show_info()

    arr1 = [10, 20, 30, 40]
    arr2 = [10, 15, 25, 45]
    compare_arrays(arr1, arr2, lambda a, b: ">" if a > b else "<" if a < b else "=")
