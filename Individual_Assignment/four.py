class Animal:
    def speak(self):
        print("The animal makes a sound")
class Dog(Animal):
    def speak(self):
        print("The dog barks: Woof! Woof!")
my_dog = Dog()
my_dog.speak()
