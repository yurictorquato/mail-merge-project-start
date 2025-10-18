PLACEHOLDER: str = "[name]"


def main() -> None:
    """Função principal do programa."""
    with open("./Input/Names/invited_names.txt") as names_file:
        names: list[str] = names_file.readlines()

    with open("./Input/Letters/starting_letter.txt") as letter_file:
        letter_contents: str = letter_file.read()

        for name in names:
            stripped_name: str = name.strip()
            new_letter: str = letter_contents.replace(PLACEHOLDER, stripped_name)

            with open(f"./Output/ReadyToSend/letter_for_{stripped_name.lower()}.txt", mode="w") as completed_letter:
                completed_letter.write(new_letter)


if __name__ == "__main__":
    main()
