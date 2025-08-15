 # Character Names
wizard = "Wizard"
elf = "Elf"
human = "Human"
dwarf = "Dwarf"

# Character HP
wizard_hp = 70
elf_hp = 100
human_hp = 150
dwarf_hp = 120

# Character Damage
wizard_damage = 150
elf_damage = 100
human_damage = 20
dwarf_damage = 80

# Dragon HP and Damage
dragon_hp = 300
dragon_damage = 50

def display_menu():
    """Show the character selection menu"""
    print("\n" + "=" * 50)
    print("BATTLESHIP GAME - Choose Your Character!")
    print("=" * 50)
    print("1. Wizard (HP: 70, Damage: 150)")
    print("2. Elf (HP: 100, Damage: 100)")
    print("3. Human (HP: 150, Damage: 20)")
    print("4. Dwarf (HP: 120, Damage: 80)")
    print("5. Exit Game")
    print("=" * 50)

def get_character_choice():
    """Ask the player for a choice"""
    while True:
        choice = input("Enter your choice (1-5): ").strip().lower()

        if choice in ['1', 'wizard']:
            return wizard, wizard_hp, wizard_damage
        elif choice in ['2', 'elf']:
            return elf, elf_hp, elf_damage
        elif choice in ['3', 'human']:
            return human, human_hp, human_damage
        elif choice in ['4', 'dwarf']:
            return dwarf, dwarf_hp, dwarf_damage
        elif choice in ['5', 'exit', 'quit']:
            return None, None, None
        else:
            print("Invalid choice! Please try again.")

def battle_dragon(character, my_hp, my_damage):
    """Battle between the player and the dragon"""
    global dragon_hp

    print(f"\nYou chose the {character}!")
    print(f"{character} HP: {my_hp}")
    print(f"Dragon HP: {dragon_hp}")
    print("=" * 50)

    while True:
        # Player attacks
        dragon_hp -= my_damage
        print(f"The {character} hits the Dragon!")
        print(f"Dragon HP: {max(0, dragon_hp)}")

        if dragon_hp <= 0:
            print(f"\n🎉 The {character} defeated the Dragon! 🎉")
            break

        # Dragon attacks
        my_hp -= dragon_damage
        print(f"The Dragon hits the {character}!")
        print(f"{character} HP: {max(0, my_hp)}")

        if my_hp <= 0:
            print(f"\n💀 The {character} was defeated by the Dragon! 💀")
            break

        print("-" * 30)

def play_game():
    """Main game loop"""
    global dragon_hp

    while True:
        display_menu()
        character, my_hp, my_damage = get_character_choice()

        if character is None:  # Exit
            print("Thanks for playing! Goodbye!")
            break

        battle_dragon(character, my_hp, my_damage)

        # Ask to play again
        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y', '1']:
            print("Thanks for playing! Goodbye!")
            break

        # Reset Dragon HP
        dragon_hp = 300

def main():
    print("Welcome to the Battleship Game!")
    print("Prepare to battle the mighty Dragon!")
    play_game()

if __name__ == "__main__":
    main()
