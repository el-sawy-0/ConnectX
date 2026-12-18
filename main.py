
import pygame

from gui.menu import MainMenu
from gui.game_screen import GameScreen


def main():

    while True:

        menu = MainMenu()
        mode, difficulty = menu.run()

        if mode == "quit":
            break

        game = GameScreen(
            mode=mode,
            difficulty=difficulty
        )

        result = game.run()

        if result == "quit":
            break

    pygame.quit()


if __name__ == "__main__":
    main()
