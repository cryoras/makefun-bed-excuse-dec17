# Hospital corners turn a bed-making detail into a medical hold: specific, visual, and instantly understood.
# The pillow signing paperwork gives the bed a bureaucracy, so the excuse escalates instead of repeating itself.
# One line, 137 characters, in the bed's own voice, with the twist landing before the final clause.
import os

TEXT = "You tucked my sheets in with hospital corners, so I'm afraid this is now a medical hold, and the pillow has already signed the paperwork."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
