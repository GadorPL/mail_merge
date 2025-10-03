PLACEHOLDER = '[name]'


with open("Input/Names/invited_names.txt") as file:
    names = file.readlines()

with open("Input/Letters/starting_letter.txt") as file:
    letter = file.read()
    for name in names:
        new_greeting = letter.replace(PLACEHOLDER, name)
        with open(f"Output/ReadyToSend/{name.strip()}.txt", "w") as new_letter:
            new_letter.write(new_greeting)
