import random

ScoreUser = []
ScoreComputer = []

while True:
    user = str(input("Enter a choice (Rock(r), Paper(p), Scissors(s): "))
    if user == "r" or user == "rock":
        user = "Rock"
    elif user == "p" or user == "paper":
        user = "Paper"
    elif user == "s" or user == "scissors":
        user = "Scissors"
    pc = random.randint(1, 9)
    if pc >= 1 and pc <= 3:
        pc = "Rock"
    elif pc >= 4 and pc <=6:
        pc = "Paper"
    elif pc >= 7 and pc <=9:
        pc = "Scissors"
    print("Your choice: ", user)
    print("Computer choice: ", pc)
    if user == pc:
        print("The result is a tie!")
    elif pc == "Rock":
        if user == "Scissors":
            print("Rock smashes Scissors, computer wins")
            ScoreComputer.append(1)
        elif user == "Paper":
            print("Paper covers Rock, you win")
            ScoreUser.append(1)
    elif pc == "Paper":
        if user == "Rock":
            print("Paper covers Rock, computer wins")
            ScoreComputer.append(1)
        elif user == "Scissors":
            print("Scissors cuts Paper, you win")
            ScoreUser.append(1)
    elif pc == "Scissors":
        if user == "Paper":
            print("Scissors cuts Paper, computer wins")
            ScoreComputer.append(1)
        elif user == "Rock":
            print("Rock smashes Scissors, you win")
            ScoreUser.append(1)

    play_again = str(input("Play again? (y/n): "))
    if play_again.lower() != "y":
        FinalScoreU = 0
        FinalScoreC = 0
        for value in ScoreUser:
            FinalScoreU += value

        for Value in ScoreComputer:
            FinalScoreC += Value
        print("Final Scores:")
        print("Computer: ", FinalScoreC)
        print("Player: ", FinalScoreU)
        break
