import json
import os

class HabitManager():
    def __init__(self):
        self.__file_name = "habits.json"
        self.__habit_list = []
        self.__finished_habits = []
        self.load()


    def save(self):
        habits = [habit.to_dict() for habit in self.__habit_list]
        finished_habits = [habit.to_dict() for habit in self.__finished_habits]
        data = habits + finished_habits

        with open(self.__file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)


    def load(self):
        if not os.path.exists(self.__file_name):
            self.__habit_list = []
            self.__finished_habits = []
            return

        with open(self.__file_name, "r", encoding="utf-8") as file:
            data = json.load(file)
            # self.__habit_list = [Habit(habit["name"], habit["count"], self, habit["count_done"], habit["is_finished"]) for habit in data]
            # for habit in self.__habit_list:
            #     if habit.get_is_finished():
            #         self.finish_habit(habit)
            for habit in data:
                if habit["is_finished"]:
                    self.__finished_habits.append(Habit(habit["name"], habit["count"], self, habit["count_done"], habit["is_finished"]))
                else:
                    self.__habit_list.append(Habit(habit["name"], habit["count"], self, habit["count_done"], habit["is_finished"]))
                    

    def add_habit(self, habit_name, habit_count):
        self.__habit_list.append(Habit(habit_name, habit_count, self))
        self.save()


    def check_in_habit(self, habit_name):
        if habit_name in self.get_habit_list_names():
            for habit in self.__habit_list:
                if habit.get_name() == habit_name:
                    habit.check_in()
                    self.save()
                    return True
        else:
            return False


    def finish_habit(self, habit):
        self.__finished_habits.append(habit)
        self.__habit_list.remove(habit)


    def remove_habit(self):
        pass


    def get_habit_list(self):
        return self.__habit_list


    def get_habit_list_names(self):
        names = [habit.get_name() for habit in self.__habit_list]
        return ", ".join(names)


    def get_finished_habits_names(self):
        names = [habit.get_name() for habit in self.__finished_habits]
        return ", ".join(names)


    def print_habits(self):
        names = [" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}")) for habit in self.__habit_list]
        return ", ".join(names)


    def print_finished_habits(self):
        names = [" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}")) for habit in self.__finished_habits]
        return ", ".join(names)



class Habit():
    def __init__(self, name, count, habit_manager, count_done=0, is_finished=False):
        self.__habit_manager = habit_manager
        self.__name = name
        self.__count = count
        self.__count_done = count_done
        self.__is_finished = is_finished


    def check_in(self):
        self.__count_done += 1

        if self.__count_done >= self.__count:
            self.finish()


    def get_count_done(self):
        return self.__count_done


    def get_count(self):
        return self.__count


    def finish(self):
        self.__is_finished = True
        self.__habit_manager.finish_habit(self)


    def get_name(self):
        return self.__name


    def get_is_finished(self):
        return self.__is_finished


    def to_dict(self):
        return {
            "name": self.__name,
            "count": self.__count,
            "count_done": self.__count_done,
            "is_finished": self.__is_finished
        }



