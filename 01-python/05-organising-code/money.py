def with_tax(price, rate=0.08):
    return round(price * (1 + rate), 2)


if __name__ == "__main__":
    print(with_tax(8.25))
