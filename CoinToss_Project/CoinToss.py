from random import randint
playing = True
winning_streak = 0
grand_prize_streak = 3

while playing:
    user_choice = input("Choose (1) Heads or (2) Tails ")
    while user_choice not in ("1", "2"):
        user_choice = input("Please type 1 for Heads or 2 for Tails ")
    user_choice = int(user_choice)
    coin_face = randint(1,2)
    
    if coin_face == user_choice :
        winning_streak += 1
        print(f"That's correct! You're on a x{winning_streak} streak!")
    else:
        print("Darn, you guessed wrong!")
        playing = False
if winning_streak >= grand_prize_streak:
    print(f"{winning_streak} wins is eligible for the grand prize! You win $100!")
elif winning_streak == grand_prize_streak - 1:
    print(f"{winning_streak} wins is within 1 of the grand prize! You win $50!")
else:
    print("You were not close enough to win the grand prize. Darn!")
