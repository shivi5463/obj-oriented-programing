class student:
    grade = 6
    print("Hi I am a student of grade", grade)

    name = "Penguin"

    def introduction(self):
        print("Hi I am a student")

    def details(self):
        print("My name is", self.name)
        print("I study in Grade", self.grade)

ob = student()
ob.introduction()
ob.details()
