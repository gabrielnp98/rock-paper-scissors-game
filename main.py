import random

user_wins = 0
computer_wins = 0

options = ["pedra", "papel", "tesoura"]

while True:
    user_input = input("Escreva pedra/papel/tesoura ou q para parar o jogo: ").lower()
    if user_input == "q":
        break
    
    if user_input not in options:
        continue

    random_number = random.randint(0, 2)
    # rock is 0, paper is 1, scissors is 2
    computer_pick = options[random_number]
    print("O computador escolheu", computer_pick + ".")

    if user_input == "pedra" and computer_pick == "tesoura":
        print("Você ganhou!")
        user_wins += 1 
        print("\n")

    elif user_input == "papel" and computer_pick == "pedra":
        print("Você ganhou!")
        user_wins += 1  
        print("\n")


    elif user_input == "tesoura" and computer_pick == "papel":
        print("Você ganhou!")
        user_wins += 1
        print("\n")


    elif user_input == computer_pick:
        print("Empatou")
        print("\n")


    else:
        print("Você perdeu!")
        computer_wins += 1
        print("\n")

        
print(f"Você ganhou {user_wins} vezes.")
print(f"O computador ganhou {computer_wins} vezes.")
print("Fim de jogo!")
