"""The Mosquito That Found You at 3 A.M. — make.fun contest entry.

One line from the mosquito, proud of its reservation.
"""
import os
LINE = "3 a.m., your left ankle by the bedpost — I booked the tasting menu and you were the chef's kiss."
def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
