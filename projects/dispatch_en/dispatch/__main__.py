"""A demo: python -m dispatch"""

from dispatch import Dispatcher, Order

ADDRESSES = ["Khreshchatyk, 1", "Khreshchatyk, 22", "Khoryva, 5", "Obolonska, 12", "Olehivska, 3", "Podil, Kontraktova, 2"]


def main():
    d = Dispatcher(ADDRESSES)
    d.receive(Order(101, "Obolonska, 12"))
    d.receive(Order(102, "Khoryva, 5"))
    d.receive(Order(103, "Khreshchatyk, 22", deadline="09:40"), urgent=True)
    d.receive(Order(104, "Olehivska, 3", deadline="09:25"), urgent=True)
    print(d)

    for courier in ["Oksana", "Taras", "Ihor"]:
        print(f"{courier} ← {d.assign(courier)}")

    courier, order = d.undo()
    print(f"undone: {courier} ← {order}")
    print(f"Mariia ← {d.assign('Mariia')}")
    print(f"Oksana ← {d.assign('Oksana')}")
    print(d)

    print("Khr… →", d.suggest("Khr"))
    print("O… →", d.suggest("O"))

    for route in [("Podil", "Obolon"), ("Center", "Podil"), ("Podil", "Obolon")]:
        print(" → ".join(route), d.route_price(*route), "UAH")
    print(d.cache_stats)


if __name__ == "__main__":
    main()
