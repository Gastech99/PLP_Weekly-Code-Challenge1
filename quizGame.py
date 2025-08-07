
play_again = "yes"

while play_again.lower() == "yes":
    score = 0

    print("\n1. Who is the current president of Senegal?")
    print("1. Ousmane Sonko")
    print("2. El Malick Ndiaye")
    print("3. Diomaye Faye")
    answer = input("Your answer (1-4): ")
    if answer == "3":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer was: Diomaye Faye")

    print("\n2. Who is the current primer minister of Senegal?")
    print("1. Ousmane Sonko")
    print("2. El Malick Ndiaye")
    print("3. Diomaye Faye")
    print("4. Birame Souleye Diop")
    answer = input("Your answer (1-4): ")
    if answer == "1":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer was: Ousmane Sonko")

    print("\n3. Who is the current president of assembly of Senegal?")
    print("1. Ousmane Sonko")
    print("2. El Malick Ndiaye")
    print("3. Diomaye Faye")
    print("4. Birame Souleye Diop")
    answer = input("Your answer (1-4): ")
    if answer == "2":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer was: El Malick Ndiaye")

    print(f"\nQuiz complete! Your score: {score}/3")

    play_again = input("Do you want to play again? (yes/no): ")

print("Thanks for playing!")
