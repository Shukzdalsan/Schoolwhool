print("shout.py is running as", __name__)


def shout(text):
    return text.upper() + "!"


if __name__ == "__main__":
    print(shout("run directly"))
