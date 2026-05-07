class WorkoutPlanner:
    def __init__(self):
        self.workouts = {}

    def add_workout(self, name, description, exercises):
        self.workouts[name] = {"description": description, "exercises": exercises}

    def remove_workout(self, name):
        if name in self.workouts:
            del self.workouts[name]

    def update_workout(self, name, description=None, exercises=None):
        if name in self.workouts:
            if description:
                self.workouts[name]["description"] = description
            if exercises:
                self.workouts[name]["exercises"] = exercises

    def get_workout(self, name):
        if name in self.workouts:
            return self.workouts[name]
        else:
            return None

class Exercise:
    def __init__(self, name, sets, reps, weight):
        self.name = name
        self.sets = sets
        self.reps = reps
        self.weight = weight

def main():
    planner = WorkoutPlanner()
    while True:
        print("1. Qo'shish")
        print("2. O'chirish")
        print("3. Yangilash")
        print("4. Ko'rish")
        print("5. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            name = input("Ism: ")
            description = input("Tavsif: ")
            exercises = []
            while True:
                exercise_name = input("Mashq nomi: ")
                sets = int(input("Takrorlar soni: "))
                reps = int(input("Qayta bajarish: "))
                weight = float(input("Og'irligi: "))
                exercises.append(Exercise(exercise_name, sets, reps, weight))
                add_more = input("Qo'shilsa yoki yo'q (ha/yo'q): ")
                if add_more.lower() != "ha":
                    break
            planner.add_workout(name, description, exercises)
        elif choice == "2":
            name = input("Ism: ")
            planner.remove_workout(name)
        elif choice == "3":
            name = input("Ism: ")
            description = input("Tavsif: ")
            exercises = []
            while True:
                exercise_name = input("Mashq nomi: ")
                sets = int(input("Takrorlar soni: "))
                reps = int(input("Qayta bajarish: "))
                weight = float(input("Og'irligi: "))
                exercises.append(Exercise(exercise_name, sets, reps, weight))
                add_more = input("Qo'shilsa yoki yo'q (ha/yo'q): ")
                if add_more.lower() != "ha":
                    break
            planner.update_workout(name, description, exercises)
        elif choice == "4":
            name = input("Ism: ")
            workout = planner.get_workout(name)
            if workout:
                print("Tavsif:", workout["description"])
                for exercise in workout["exercises"]:
                    print("Mashq:", exercise.name)
                    print("Takrorlar soni:", exercise.sets)
                    print("Qayta bajarish:", exercise.reps)
                    print("Og'irligi:", exercise.weight)
            else:
                print("Topilmadi")
        elif choice == "5":
            break

if __name__ == "__main__":
    main()