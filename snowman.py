from game_logic import play_game


if __name__ == '__main__':
    while True:
        play_game()
        wants_replay = input('Want to play again? (y or any key to quit) ')
        if wants_replay.lower() != 'y':
            break
