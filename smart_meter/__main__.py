import argparse

from .meter import Store, simulate_reading


def main():
    p = argparse.ArgumentParser(description="Smart meter simulator")
    p.add_argument("--count", type=int, default=60, help="one-minute readings to add")
    p.add_argument("--rate", type=float, required=True, help="price per kWh")
    args = p.parse_args()

    store = Store()
    for _ in range(args.count):
        store.add(*simulate_reading())
    total = store.total_kwh()
    print(f"Total energy: {total:.3f} kWh")
    print(f"Estimated cost: {total * args.rate:.2f}")


if __name__ == "__main__":
    main()
