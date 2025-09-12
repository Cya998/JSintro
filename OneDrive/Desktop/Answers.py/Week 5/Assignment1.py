class Mystic:
    def __init__(self, name, breed, element):
        self.name = name
        self.breed = breed  
        self.element = element

    def info(self):
        print(f"This is {self.name}. It is a {self.breed}. {self.name} predicts a great adventure ahead!")
        print(f"{self.name} controls the element of {self.element} ✨")

    def behaviour(self):
        print(f"{self.name} channels the {self.element}, creating a mesmerizing display of power.\n")
    

class Aetherine(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Air with eerie whispers, cloaking allies in shadow 🌫️")

class Snortle(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Time-Slumber (yawns... and time itself slows 😴🐌)")

class Lumina(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Light that shines brightly, illuminating the darkest paths 🌟")

class Bibble(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Water that bubbles with joy, splashing around playfully 💧")

class Zephyra(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Wind that twirls gracefully with elegance 🌬️")

class Muddlepuff(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Confusion magic that causes laughter and chaos 🤪")

class Dibbledoo(Mystic):
    def __init__(self, name, breed):
        super().__init__(name, breed, "Hexflame—warm to touch but cursed at heart 🔥💀")


# Dictionary for easier selection
Mystics = {
    "1": Aetherine("Aetherine", "Shadow Whisperer Breed"),
    "2": Snortle("Snortle", "Eternal Slumber Breed"),
    "3": Lumina("Lumina", "Light Bearer Breed"),
    "4": Bibble("Bibble", "Radiant Joy Breed"),
    "5": Zephyra("Zephyra", "Wind Dancer Breed"),
    "6": Muddlepuff("Muddlepuff", "Confusion Breed"),
    "7": Dibbledoo("Dibbledoo", "Twilight Hex Breed")
}

print("Choose your Mystic companion! 🧚🏽‍♀️✨\n")
companions = input("Enter the number of your chosen Mystic (1-7): ").strip()

if companions in Mystics:
    pookie = Mystics[companions]
    pookie.info()
    pookie.behaviour()
else:
    print("That Mystic does not exist... the forest remains silent. 🌲😶")
