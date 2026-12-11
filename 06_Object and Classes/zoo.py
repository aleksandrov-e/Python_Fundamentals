class Zoo:
    __count_of_animals = 0

    def __init__(self, name):
        self.name = name
        self.mammals = []
        self.fishes = []
        self.birds = []

    def add_animal(self, species, name):
        if species == "mammal":
            self.mammals.append(name)
        elif species == "fish":
            self.fishes.append(name)
        elif species == "bird":
            self.birds.append(name)
        else:
            return

        Zoo.__count_of_animals += 1

    def get_info(self, species):
        if species == "mammal":
            result = f"Mammals in {self.name}: {', '.join(self.mammals)}"
        elif species == "fish":
            result = f"Fishes in {self.name}: {', '.join(self.fishes)}"
        elif species == "bird":
            result = f"Birds in {self.name}: {', '.join(self.birds)}"

        result += f"\nTotal animals: {Zoo.__count_of_animals}"
        return result


name_of_the_zoo = input()
zoo = Zoo(name_of_the_zoo)

n = int(input())

for i in range(n):
    animal_info = input().split()
    species = animal_info[0]
    name = animal_info[1]
    zoo.add_animal(species, name)

specie = input()
print(zoo.get_info(specie))