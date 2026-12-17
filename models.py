import json
import os

class MoodLog():
    def __init__(self):
        self.mood_list = []
        self.days_logged = 0
        self.logged_today = False
        self.average = "Finns inga loggade humör"
        self.emojis = {1: "😠", 2: "😕", 3: "😐", 4: "🙂", 5: "😁",}

        self.day_mood_start_value = {
            "number": "Inte loggat",
            "emoji": "",
            "comment": ""
        }
        self.day_mood = self.day_mood_start_value
        

    def log_mood(self, number, comment):

        if self.logged_today:
            return f"Du har redan loggat dagens humör"

        if not number.isdigit():
            return f"Måste vara ett nummer"
        number = int(number)

        if not (1 <= number <= 5):
            return f"Välj mellan 1 och 5"

        
        self.day_mood = {
            "number": number,
            "emoji": self.emojis[number],
            "comment": f' - "{comment}"'
        }

        self.mood_list.append(number)
        self.days_logged = len(self.mood_list)
        self.logged_today = True
        return f"Du har nu loggat dagens humör"
        

    def skip_day(self):
        self.logged_today = False
        self.day_mood = self.day_mood_start_value


    def average_mood(self):
        self.days_logged = len(self.mood_list)
        if self.days_logged:
            self.average = round(sum(self.mood_list) / self.days_logged, 1)
        return self.average


    def to_dict(self):
        return {
            "type": "mood_log",
            "logged_today": self.logged_today,
            "mood_list": self.mood_list,
            "day_mood": self.day_mood
        }




class HabitManager():
    def __init__(self, mood_log):
        self.mood_log = mood_log
        self.__file_name = "habits.json"
        self.__habit_list = []
        self.__finished_habits = []
        self.day = 0
        self.week = 0
        self.day_names = ["Mån", "Tis", "Ons", "Tors", "Fre", "Lör", "Sön"]
        self.day_name = "Mån"
        self.load()


    def save(self):
        habits = [habit.to_dict() for habit in self.__habit_list]
        finished_habits = [habit.to_dict() for habit in self.__finished_habits]
        data = habits + finished_habits + [{"type": "day/week", "day": self.day, "week": self.week}] + [self.mood_log.to_dict()]

        with open(self.__file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)


    def load(self):
        if not os.path.exists(self.__file_name):
            self.__habit_list = []
            self.__finished_habits = []
            return

        with open(self.__file_name, "r", encoding="utf-8") as file:
            data = json.load(file)

            for item in data:
                if item["type"] == "day/week":
                    self.day = item["day"]
                    self.week = item["week"]
                    day_index = self.day % 7
                    self.day_name = self.day_names[day_index]

                elif item["type"] == "mood_log":
                    self.mood_log.logged_today = item["logged_today"]
                    self.mood_log.mood_list = item["mood_list"]
                    self.mood_log.day_mood = item["day_mood"]
                    
                elif item["is_finished"]:
                    if item["type"] == "daily":
                        self.__finished_habits.append(DailyHabit(item["name"], item["count"], self, item["type"], item["count_done"], item["is_finished"], item["daily_streak"]))
                    elif item["type"] == "weekly":
                        self.__finished_habits.append(WeeklyHabit(item["name"], item["count"], self, item["type"], item["start_week"], item["count_done"], item["is_finished"], item["week_results"]))
                                            
                else:
                    if item["type"] == "daily":
                        self.__habit_list.append(DailyHabit(item["name"], item["count"], self, item["type"], item["count_done"], item["is_finished"], item["daily_streak"]))
                    elif item["type"] == "weekly":
                        self.__habit_list.append(WeeklyHabit(item["name"], item["count"], self, item["type"], item["start_week"], item["count_done"], item["is_finished"], item["week_results"]))
                            

    def add_habit(self, habit_name, habit_count, habit_type):
        if habit_name in self.get_habit_list_names():
            return f"Vanan finns redan"

        if not habit_count.isdigit():
            return f"Måste vara ett nummer"
        
        habit_count = int(habit_count)
        if not (100 >= habit_count > 0):
            return f"Välj ett nummer 1-100"
        
        if habit_type.lower() == "daily":
            self.__habit_list.append(DailyHabit(habit_name, habit_count, self, habit_type))
            self.save()
            return f"Du har lagt till vanan"
        elif habit_type.lower() == "weekly":
            self.__habit_list.append(WeeklyHabit(habit_name, habit_count, self, habit_type, self.week))
            self.save()
            return f"Du har lagt till vanan"
        else:
            return f"Välj en av typerna"
        

    def edit_habit(self, habit_name, alternative, new_value):
        habit_names = self.get_habit_list_names() + self.get_finished_habits_names()
        
        if habit_name not in habit_names:
            return f"Vanan finns inte"

        if alternative == "1" and new_value in habit_names:
            return f"Vanan kan inte ha samma namn som en annan vana"
        
        for habit in (self.__habit_list + self.__finished_habits):
            if habit.get_name() == habit_name:
                message = habit.edit(alternative, new_value)
                self.save()
                if habit in self.__habit_list:
                    if habit.get_count_done() >= habit.get_count():
                        habit.finish()
                if habit in self.__finished_habits:
                    if habit.get_count_done() < habit.get_count():
                        habit.set_is_finished(False)
                        self.__finished_habits.remove(habit)
                        self.__habit_list.append(habit)
                        self.save()
                return message
        

    def check_in_habit(self, habit_name):
        if not habit_name in self.get_habit_list_names():
            return f"\nVanan finns inte"
        
        for habit in self.__habit_list:
            if habit.get_name() == habit_name:
                habit.check_in()
                self.save()
                return f"\nDu har checkat in vanan"
        

    def finish_habit(self, habit):
        self.__finished_habits.append(habit)
        self.__habit_list.remove(habit)
        self.save()


    def remove_habit(self, habit_name):
        habit_names = self.get_habit_list_names() + self.get_finished_habits_names()
        if not habit_name in habit_names:
            return f"Vanan finns inte"

        for habit in self.__habit_list:
            if habit.get_name() == habit_name:
                self.__habit_list.remove(habit)
                self.save()
                return f"Vanan har tagits bort"
        for habit in self.__finished_habits:
            if habit.get_name() == habit_name:
                self.__finished_habits.remove(habit)
                self.save()
                return f"Vanan har tagits bort"


    def skip_day(self):
        self.day += 1
        day_index = self.day % 7
        self.day_name = self.day_names[day_index]
        if self.day % 7 == 0:
            self.week += 1

        for habit in self.__habit_list:
            if habit.get_type() == "daily":
                habit.set_count_done(0)
                habit.end_streak()
                habit.set_is_finished(False)

            elif habit.get_type() == "weekly":
                if self.day % 7 == 0:
                    habit.set_is_finished(False)
                    habit.add_week_result(False, self.week-1)
                    habit.set_count_done(0)


        for habit in self.__finished_habits.copy():
            if habit.get_type() == "daily":
                habit.set_count_done(0)
                habit.change_streak()
                habit.set_is_finished(False)
                self.__habit_list.append(habit)
                self.__finished_habits.remove(habit)

            elif habit.get_type() == "weekly":
                if self.day % 7 == 0:
                    habit.set_is_finished(False)
                    habit.add_week_result(True, self.week-1)
                    habit.set_count_done(0)
                    self.__habit_list.append(habit)
                    self.__finished_habits.remove(habit)

        self.save()


    def get_habit_list(self):
        return self.__habit_list

    def get_daily_habits(self):
        daily_habits = []
        for habit in self.__habit_list:
            if habit.get_type() == "daily":
                daily_habits.append([habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}", f"{habit.daily_streak}🔥"])
        return daily_habits

    def get_weekly_habits(self):
        weekly_habits = []
        for habit in self.__habit_list:
            if habit.get_type() == "weekly":
                weekly_habits.append([habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}"])
        return weekly_habits


    def get_habit_list_names(self):
        names = [habit.get_name() for habit in self.__habit_list]
        return names


    def get_finished_habits_names(self):
        names = [habit.get_name() for habit in self.__finished_habits]
        return names


    # def print_habits(self):
    #     daily_habits = []
    #     weekly_habits = []
    #     for habit in self.__habit_list:
    #         if habit.get_type() == "daily":
    #             daily_habits.append(" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}", f"{habit.daily_streak}🔥")))
    #         elif habit.get_type() == "weekly":
    #             weekly_habits.append(" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}")))
                    
    #     return f"Dagliga vanor: {", ".join(daily_habits)}\nVeckomål: {", ".join(weekly_habits)}"


    def print_finished_habits(self):
        daily_habits = []
        weekly_habits = []
        for habit in self.__finished_habits:
            if habit.get_type() == "daily":
                daily_habits.append(" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}", f"{habit.daily_streak}🔥")))
            elif habit.get_type() == "weekly":
                weekly_habits.append(" ".join((habit.get_name(), f"{habit.get_count_done()}/{habit.get_count()}")))
                    
        return f"Avklarade dagliga vanor idag: {", ".join(daily_habits)}\nAvklarade veckomål den här veckan: {", ".join(weekly_habits)}"


    def print_week_results(self):
        habits = self.__habit_list + self.__finished_habits
        weekly_habits = []
        start_weeks = []
        print_results = []

        for habit in habits:
            if habit.get_type() == "weekly":
                weekly_habits.append(habit)

        if not weekly_habits:
            return f"Finns ingen statistik"
        
        for habit in weekly_habits:
            start_weeks.append(habit.start_week)

        start_print_week = min(start_weeks)
        for week in range(start_print_week, self.week):
            print_results.append(f"\n\nVecka {(week % 52) + 1}:")
            for habit in weekly_habits:
                if week >= habit.start_week:
                    week_result = "Inte tillagt"
                    week_count = "?/?"

                    for result in habit.week_results:
                        if week == result[0]:
                            week_result = result[1]
                            week_count = result[2]
                            
                    print_results.append(f"\n{habit.get_name()} {week_count} {week_result}")
        return "".join(print_results)
                    



class Habit():
    def __init__(self, name, count, habit_manager, habit_type, count_done=0, is_finished=False):
        self.__habit_manager = habit_manager
        self.__habit_type = habit_type
        self.__name = name
        self.__count = count
        self.__count_done = count_done
        self.__is_finished = is_finished


    def check_in(self):
        self.__count_done += 1

        if self.__count_done >= self.__count:
            self.finish()

    def edit(self, alternative, new_value):
        if alternative == "1":
            self.__name = new_value
            return f"Du har bytt namn på vanan till {new_value}"
        
        elif alternative == "2":
            if not new_value.isdigit():
                return f"Måste vara ett nummer"
            
            new_value = int(new_value)
            if not (100 >= new_value > 0):
                return f"Välj ett nummer 1-100"
            
            self.__count = new_value
            return f"Du har bytt hur många incheckningar som behövs på vanan"
            

    def get_count_done(self):
        return self.__count_done


    def set_count_done(self, value):
        self.__count_done = value


    def get_count(self):
        return self.__count


    def finish(self):
        self.__is_finished = True
        self.__habit_manager.finish_habit(self)


    def get_name(self):
        return self.__name


    def get_is_finished(self):
        return self.__is_finished

    def set_is_finished(self, value):
        self.__is_finished = value

    def get_type(self):
        return self.__habit_type


    def to_dict(self):
        return {
            "name": self.__name,
            "count": self.__count,
            "count_done": self.__count_done,
            "is_finished": self.__is_finished,
            "type": self.__habit_type
        }


class DailyHabit(Habit):
    def __init__(self, name, count, habit_manager, habit_type, count_done=0, is_finished=False, daily_streak=0):
        super().__init__(name, count, habit_manager, habit_type, count_done, is_finished)
        self.daily_streak = daily_streak

    def change_streak(self):
        self.daily_streak += 1

    def end_streak(self):
        self.daily_streak = 0


    def to_dict(self):
        return {
            "name": self.get_name(),
            "count": self.get_count(),
            "count_done": self.get_count_done(),
            "is_finished": self.get_is_finished(),
            "type": self.get_type(),
            "daily_streak": self.daily_streak
        }



class WeeklyHabit(Habit):
    def __init__(self, name, count, habit_manager, habit_type, start_week, count_done=0, is_finished=False, week_results=None):
        super().__init__(name, count, habit_manager, habit_type, count_done, is_finished)
        self.start_week = start_week
        self.week_results = list(week_results) if week_results is not None else []


    def add_week_result(self, result, week):
        emoji = "❌"
        if result:
            emoji = "✅"

        self.week_results.append((week, emoji, f"{self.get_count_done()}/{self.get_count()}"))


    def to_dict(self):
        return {
            "name": self.get_name(),
            "count": self.get_count(),
            "count_done": self.get_count_done(),
            "is_finished": self.get_is_finished(),
            "type": self.get_type(),
            "start_week": self.start_week,
            "week_results": self.week_results
        }