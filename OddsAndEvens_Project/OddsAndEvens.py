from random import randint
welcome_banner = """
                Welcome to Odds and Evens!

    This game simulates a hand game between two 
    players. Each player holds up a hidden amount
    of fingers on one hand. One player chooses 
    whether the sum will be "odd" or "even". Then,
    each player shows their hand, and you take the
    total of the number of fingers and see who wins.

    For example, if player1 chooses "odd" and the
    sum of the fingers is 4, player1 loses.
"""
print(welcome_banner)

player_name = input("Enter your name: ")
num_player_fingers = input("Number of fingers to hold up (1-5): ")
while num_player_fingers not in ("1", "2", "3", "4", "5"):
    num_player_fingers = input("Please type a number from 1 to 5: ")
num_player_fingers = int(num_player_fingers)
num_computer_fingers = randint(1, 5)

player_choice = input("Will the sum be odd or even? ").strip().lower()
while player_choice != "odd" and player_choice != "even":
    player_choice = input("Please type odd or even: ").strip().lower()
sum_fingers = num_player_fingers + num_computer_fingers
print(f"The computer held up {num_computer_fingers} fingers")
print(f"The sum of the fingers is: {sum_fingers}")
if sum_fingers % 2 == 0 and player_choice == "even":
    print(f"{player_name} wins!")
elif sum_fingers % 2 != 0 and player_choice == "odd":
    print(f"{player_name} wins!")
else:
    print("The computer wins!")
