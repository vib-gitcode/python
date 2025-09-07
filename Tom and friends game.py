class VirtualPet:
    def __init__(self, name="Buddy"):
        self.name = name
        self.hunger = 50
        self.happiness = 50
        self.energy = 100

    def get_status(self):
        print(f"\n--- {self.name}'s Status ---")
        print(f"Hunger: {self.hunger}/100 {'(Hungry!)' if self.hunger >= 70 else ''}")
        print(f"Happiness: {self.happiness}/100 {'(Sad!)' if self.happiness <= 30 else ''}")
        print(f"Energy: {self.energy}/100 {'(Tired!)' if self.energy <= 30 else ''}")
        print("--------------------------")

    def feed(self):
        print(f"{self.name} is eating...")
        self.hunger = max(0, self.hunger - 30)
        self.happiness = min(100, self.happiness + 10)
        self.energy = max(0, self.energy - 5)
        self.check_status_message()

    def play(self):
        print(f"{self.name} is playing...")
        self.happiness = min(100, self.happiness + 30)
        self.hunger = min(100, self.hunger + 10)
        self.energy = max(0, self.energy - 20)
        self.check_status_message()

    def sleep(self):
        print(f"{self.name} is sleeping peacefully...")
        self.energy = min(100, self.energy + 50)
        self.hunger = min(100, self.hunger + 5)
        self.happiness = min(100, self.happiness + 5)
        self.check_status_message()

    def check_status_message(self):
        if self.hunger >= 90:
            print(f"{self.name} is very hungry! You should feed them.")
        if self.happiness <= 10:
            print(f"{self.name} is very sad! Play with them!")
        if self.energy <= 10:
            print(f"{self.name} is exhausted! Time for a nap.")

def virtual_pet_game():
    pet_name = input("What would you like to name your virtual pet? ")
    my_pet = VirtualPet(pet_name)

    print(f"\nWelcome to your new pet adventure with {my_pet.name}!")
    print("Commands: feed, play, sleep, status, exit")

    while True:
        my_pet.get_status()
        command = input("What do you want to do? ").lower().strip()

        if command == "feed":
            my_pet.feed()
        elif command == "play":
            if my_pet.energy <= 10:
                print(f"{my_pet.name} is too tired to play right now!")
            else:
                my_pet.play()
        elif command == "sleep":
            my_pet.sleep()
        elif command == "status":
            pass # Status is already printed at the beginning of the loop
        elif command == "exit":
            print(f"Goodbye, {my_pet.name}!")
            break
        else:
            print("Invalid command. Please choose from: feed, play, sleep, status, exit")

if __name__ == "__main__":
    virtual_pet_game()
