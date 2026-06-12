from abc import ABC, abstractmethod
import random

# ==========================
# CLAMP FUNCTION
# ==========================

def clamp(value):
    if value < 0:
        return 0
    elif value > 100:
        return 100
    return value


# ==========================
# ABSTRACT CLASS
# ==========================

class Character(ABC):

    @abstractmethod
    def action(self):
        pass


# ==========================
# PLAYER CLASS
# ==========================

class Player(Character):

    def __init__(self):
        self.name = "Survivor"
        self.health = 100
        self.energy = 100
        self.food = 100
        self.score = 0

    def action(self):
        print("Performing action...")

    # ==========================
    # EAT
    # ==========================
    def eat(self):
        if self.food < 0:
            print("food finished")
        loss = random.randint(15, 30)
        self.food -= loss
        self.food = clamp(self.food)

        health_gain = random.randint(15, 20)
        energy_gain = random.randint(15, 20)

        self.health += health_gain
        self.energy += energy_gain

        self.health = clamp(self.health)
        self.energy = clamp(self.energy)

        print("\n🍽 EATING FOOD...")
        print(f"-{loss} Food")
        print(f"+{health_gain} Health")
        print(f"+{energy_gain} Energy")

    # ==========================
    # REST
    # ==========================
    def rest(self):

        gain = random.randint(20, 40)
        self.energy += gain
        self.energy = clamp(self.energy)

        print(f"\n🛌 Resting... +{gain} Energy")

    # ==========================
    # STATUS
    # ==========================
    def show_status(self, day):

        print("\n============================")
        print(f"DAY : {day}/7")
        print("Health :", self.health)
        print("Energy :", self.energy)
        print("Food   :", self.food)
        print("Score  :", self.score)
        print("============================")


# ==========================
# ANIMALS
# ==========================

class Animal(Character):

    def __init__(self, name):
        self.name = name

    def action(self):
        pass

    def attack(self, player):

        print(f"\n💀 {self.name} attacks!")

        damage = random.randint(15, 30)
        player.health -= damage
        player.health = clamp(player.health)

        energy_loss = random.randint(15, 30)
        player.energy -= energy_loss
        player.energy = clamp(player.energy)

        print(f"⚡ Lost {damage} Health")
        print(f"⚡ Lost {energy_loss} Energy")


class Wolf(Animal):
    def __init__(self):
        super().__init__("Wolf")


class Bear(Animal):
    def __init__(self):
        super().__init__("Bear")


class Snake(Animal):
    def __init__(self):
        super().__init__("Snake")


# ==========================
# GAME CLASS
# ==========================

class ForestSurvivals:

    def __init__(self):
        self.player = Player()
        self.day = 1
        self.total_days = 7

    # --------------------------
    # EXPLORE
    # --------------------------
    def explore(self):

        if self.player.energy < 20:
            print("\n⚡ Not enough energy to explore!")
            return

        energy_used = random.randint(15, 30)
        self.player.energy -= energy_used
        self.player.energy = clamp(self.player.energy)

        found_food = random.randint(10, 30)
        self.player.food += found_food
        self.player.food = clamp(self.player.food)

        self.player.score += 20

        print("\n🔍 Exploring...")
        print(f"-{energy_used} Energy")
        print(f"+{found_food} Food")
        print("+20 Score")

    # --------------------------
    # HUNT
    # --------------------------
    def hunt(self):

        if self.player.energy < 20:
            print("\n⚡ Not enough energy to hunt!")
            return

        energy_used = random.randint(20, 35)

        self.player.energy -= energy_used
        self.player.energy = clamp(self.player.energy)

        success = random.choice([True, False])

        if success:

            gain = random.randint(15, 25)

            self.player.food += gain
            self.player.food = clamp(self.player.food)

            self.player.score += 25

            print("\n🏹 Hunt Success!")
            print(f"+{gain} Food")
            print("+25 Score")

        else:
            print("\n❌ Hunt Failed")

    # --------------------------
    # REST
    # --------------------------
    def rest(self):
        self.player.rest()

    # --------------------------
    # NEXT DAY
    # --------------------------
    def next_day(self):

        print("\n================================")
        print(f"DAY {self.day}")
        print("================================")


        event = random.choice(["attack", "safe", "forest_fire"])

        if event == "attack":

            

            enemy = random.choice([Wolf(), Bear(), Snake()])
            print(f"👀 {enemy.name} attack")

            enemy.attack(self.player)

        elif event == "forest_fire":

            print("\n🔥 FOREST FIRE BREAKS OUT!")

            health_damage = random.randint(20, 40)
            energy_damage = random.randint(25, 45)

            self.player.health -= health_damage
            self.player.energy -= energy_damage

            self.player.health = clamp(self.player.health)
            self.player.energy = clamp(self.player.energy)

            print(f"💀 Health -{health_damage}")
            print(f"⚡ Energy -{energy_damage}")

        else:
            print("\n🛡 Safe Night... You survived peacefully.")

        self.day += 1

        if self.day <= self.total_days:
            print(f"\n🌞 DAY {self.day} STARTED")

    # --------------------------
    # GAME CHECK
    # --------------------------
    def check_game(self):

        # WIN CONDITION
        if self.day > self.total_days:
            print("\n🏆 YOU WIN!")
            print("Survived 7 Days Successfully!")
            print("Final Score:", self.player.score)
            return True

        # GAME OVER CONDITIONS
        if self.player.health <= 0:
            print("\n💀 GAME OVER!")
            print("Health reached 0.")
            print("Final Score:", self.player.score)
            return True

        if self.player.food <= 0:
            print("\n💀 GAME OVER!")
            print("Food is Finished.")
            print("Final Score:", self.player.score)
            return True

        if self.player.energy <= 0:
            print("\n💀 GAME OVER!")
            print("Energy reached 0.")
            print("Final Score:", self.player.score)
            return True

        return False

    # --------------------------
    # GAME START
    # --------------------------
    def start(self):

        while True:

            self.player.show_status(self.day)

            print("\n1. Explore")
            print("2. Hunt")
            print("3. Rest")
            print("4. Eat Food")
            print("5. Next Day")
            print("6. Exit")

            choice = input("\nEnter choice: ")

            if choice == "1":
                self.explore()

            elif choice == "2":
                self.hunt()

            elif choice == "3":
                self.rest()

            elif choice == "4":
                self.player.eat()

            elif choice == "5":
                self.next_day()

            elif choice == "6":
                print("\nExiting game...")
                break

            else:
                print("\n❌ Invalid Choice!")

            if self.check_game():
                break


# ==========================
# RUN GAME
# ==========================

game = ForestSurvivals()
game.start()