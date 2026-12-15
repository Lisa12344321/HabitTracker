from models import *
from nicegui import ui

def show_menu():
    print("\nMeny")
    print("1. Lägg till vana")
    print("2. Checka in vana")
    print("3. Redigera vana")
    print("4. Ta bort vana")
    print("5. Visa veckostatistik")
    print("6. Logga dagens humör")
    print("7. Skippa dag")
    print("8. Avsluta")

    print(f"\n{habit_manager.day_name} Vecka {(habit_manager.week % 52) + 1}")
    print(f"Dagens humör: {mood_log.day_mood["number"]} {mood_log.day_mood["emoji"]} {mood_log.day_mood["comment"]}")
    print(f"Genomsnittligt humör: {mood_log.average_mood()} | {mood_log.days_logged} dagar loggade")

    print(f"\n{habit_manager.print_habits()}")
    print(f"\n{habit_manager.print_finished_habits()}")

mood_log = MoodLog()
habit_manager = HabitManager(mood_log)

with ui.row().classes("w-full no-wrap"):
    #Huvudinnehåll
    with ui.column().classes("flex-grow h-screen overflow-y-auto p-4"):
        ui.label("Habit Tracker").classes("text-2xl")

    #Sidebar
    with ui.column().classes("w-64 h-screen bg-gray-200 p-4 shrink-0"):
        ui.label("Sidebar")





while True:
    show_menu()
    user_input = input("\nVälj alternativ (1-8): ").strip()

    if user_input == "1":
        habit_name = input("Namn på vana (T.ex. Dricka 2L vatten): ").strip()
        habit_count = input("Hur många gånger det ska gå att checka in vanan (T.ex. 2) (1-100): ").strip()
        habit_type = input("Vilken typ av vana (daily eller weekly): ").strip()
        print(habit_manager.add_habit(habit_name, habit_count, habit_type))

    elif user_input == "2":
        habit_name = input("Namn på vana att checka in: ").strip()
        print(habit_manager.check_in_habit(habit_name))
            

    elif user_input == "3":
        habit_name = input("Vilken vana vill du redigera?: ").strip()
        print("\n1. Ändra namn")
        print("2. Ändra antal incheckningar som behövs")
        alternative = input("\nVälj alternativ (1-2): ")

        if alternative == "1":
            new_name = input("Ändra namn till: ").strip()
            print(habit_manager.edit_habit(habit_name, alternative, new_name))
        elif alternative == "2":
            new_count = input("Ändra antal incheckningar som behövs till: ").strip()
            print(habit_manager.edit_habit(habit_name, alternative, new_count))
        else:
            print("Välj mellan 1 och 2")


    elif user_input == "4":
        habit_name = input("Vilken vana vill du ta bort?: ").strip()
        print(habit_manager.remove_habit(habit_name))

    elif user_input == "5":
        print("Veckostatistik")
        print(habit_manager.print_week_results())

    elif user_input == "6":
        mood_number = input("Hur var ditt humör idag (1-5)?: ").strip()
        mood_comment = input("Kommentar: ").strip()
        print(mood_log.log_mood(mood_number, mood_comment))
        habit_manager.save()

    elif user_input == "7":
        print("Skippar dag")
        habit_manager.skip_day()
        mood_log.skip_day()

    elif user_input == "8":
        print("Avslutar...")
        break

    else:
        print("Välj mellan 1 och 8")

habit_manager.save()


#ui.run()