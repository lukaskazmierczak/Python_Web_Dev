from random import randint


def display_welcome_banner():
    welcome_banner = """
                   Welcome to Fifty To Win!

        This is a dice game between two players, the user
        and a computer opponent. The game is played in rounds.

        In each round:

        - Each player rolls two dice.

        - If the parity of the sum of the roll and the round
        number is the same, the player gets the sum of the
        roll added to their points.

        - The game continues until a player reaches 50 or more points.

        - If both players reach 50 or more points in the same round and
        have the same score, then the game is a tie.

        Note: Parity is whether a number is even or odd.
    """

    print(welcome_banner)


def roll_dice():
    return randint(1, 6) + randint(1, 6)
def is_even(number):
    return number % 2 == 0
def is_odd(number):
    return number % 2 != 0
def has_parity_match(player_roll, round_number):
    if is_even(player_roll) and is_even(round_number):
        return True
    elif is_odd(player_roll) and is_odd(round_number):
        return True
    else:
        return False
def display_round_stats(user_name, user_roll, computer_roll, round_number, user_score, computer_score):
    print(f"Round number: {round_number}")
    print(f"{user_name} rolled {user_roll}")
    print(f"The computer rolled {computer_roll}\n")
    print(f"{user_name}'s score: {user_score}")
    print(f"Computer's score: {computer_score}")



display_welcome_banner()

user_score = 0
computer_score = 0
round_number = 0

user_name = input("Enter your name: ")

while True:
    input("Roll dice (press enter): ")

    round_number += 1
    user_roll = roll_dice()
    computer_roll = roll_dice()


    if has_parity_match(user_roll, round_number):
        user_score += user_roll
        print(f"{user_name} gets {user_roll} added to their points!")

    if has_parity_match(computer_roll, round_number):
        computer_score += computer_roll
        print(f"Computer gets {computer_roll} added to their points!")

    display_round_stats(user_name, user_roll, computer_roll, round_number, user_score, computer_score)
    if user_score >= 50 or computer_score >= 50:
        break


if user_score > computer_score:
    print(f"{user_name} wins the game!")
elif computer_score > user_score:
    print("Computer wins the game!")
else:
    print("It's a tie!")
