secret_number=7
guess_count=0
guess=0
while guess_count !=secret_number:
    guess_count +=1
    guess=int(input("guess the number between 1 and 10:"))
    print(f"you guessed the number in {guess_count}tries! ")