import os

LINE = (
    "I didn't drop you: the microwave was screaming on my channel, "
    "47 devices were elbowing for one bar, and my red light finally "
    "took the union break it's begged for since 2019."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
