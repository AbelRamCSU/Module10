class Animal:
    def speak(self):
        print("hello")
    def display(self):
        print("my name is object")
    def move(self):
        print("running")
    

class Baby(Animal):
    def speak(self):
        print("dad")
    def display(self):
        print("baby is ugly")
    def move(self):
        print("Quick side step with dash")

class Cow(Animal):
    def speak(self):
        print("Milk")
    def display(self):
        print("I am a cow")
    def move(self):
        print("I move with violent intent")

class Turtle(Animal):
    def speak(self):
        print("turtle.")
    def display(self):
        print("turtle.")
    def move(self):
        print("I move very turtlely")

class Person:
    def speak(self):
        print("words")


def animal_attributes(a):
    if not isinstance(a,Animal):
        print("not an animal!")
        return NotImplemented
    a.speak()
    a.move()
    a.display()

animal = Animal
baby = Baby()
cow = Cow()
turtle = Turtle()
person = Person()
animal_attributes(animal)
animal_attributes(baby)
animal_attributes(cow)
animal_attributes(turtle)
animal_attributes(person)
