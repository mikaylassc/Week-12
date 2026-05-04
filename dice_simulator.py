"""
Mikayla Settles-Chambers
CMSC-111
Spring 2026
Week 12 - Assignment 3
AI Usage: Chat GPT - 5.3
"""
import random
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


def roll_dice():
    """Roll two dice and return values."""
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2


def display_dice(die1, die2):
    """Display dice images."""
    img1 = mpimg.imread(f"dice{die1}.png")
    img2 = mpimg.imread(f"dice{die2}.png")

    fig, axes = plt.subplots(1, 2)

    axes[0].imshow(img1)
    axes[0].set_title(f"Dice 1: {die1}")
    axes[0].axis("off")

    axes[1].imshow(img2)
    axes[1].set_title(f"Dice 2: {die2}")
    axes[1].axis("off")

    plt.show()


def main():
    die1, die2 = roll_dice()

    print(f"Dice 1 rolled: {die1}")
    print(f"Dice 2 rolled: {die2}")

    display_dice(die1, die2)


if __name__ == "__main__":
    main()