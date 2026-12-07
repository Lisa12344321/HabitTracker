from models import *

def show_menu():
    print("\nMeny")
    print("1. Lägg till vana")
    print("2. Checka in vana")
    print("3. Redigera vana")
    print("4. Ta bort vana")
    print("5. Visa veckostatistik")
    print("6. Skippa dag")
    print("7. Avsluta")

    print(f"{habit_manager.day_name} Vecka {(habit_manager.week % 52) + 1}")

    print(f"\n{habit_manager.print_habits()}")
    print(f"\n{habit_manager.print_finished_habits()}")


habit_manager = HabitManager()

while True:
    show_menu()
    user_input = input("\nVälj alternativ (1-7): ")

    if user_input == "1":
        habit_name = input("Namn på vana (T.ex. Dricka 2L vatten): ")
        habit_count = input("Hur många gånger det ska gå att checka in vanan (T.ex. 2) (1-100): ")
        habit_type = input("Vilken typ av vana (daily eller weekly): ")

        habit_manager.add_habit(habit_name, habit_count, habit_type)
        print(habit_manager.add_habit(habit_name, habit_count, habit_type))

    elif user_input == "2":
        habit_name = input("Namn på vana att checka in: ")
        if habit_manager.check_in_habit(habit_name):
            print("\nDu har checkat in vanan")
        else:
            print("\nVanan finns inte")
            

    elif user_input == "3":
        print("Redigera vana")
        habit_name = input("Vilken vana vill du redigera?: ")
        print("\n1. Ändra namn")
        print("2. Ändra antal incheckningar som behövs")
        alternative = input("\nVälj alternativ (1-2): ")

        if alternative == "1":
            new_name = input("Ändra namn till: ")
            habit_manager.edit_habit(habit_name, alternative, new_name)
            print(habit_manager.edit_habit(habit_name, alternative, new_name))
        elif alternative == "2":
            new_count = input("Ändra antal incheckningar som behövs till: ")
            habit_manager.edit_habit(habit_name, alternative, new_count)
            print(habit_manager.edit_habit(habit_name, alternative, new_count))
        else:
            print("Välj mellan 1 och 2")


    elif user_input == "4":
        print("Ta bort vana")


    elif user_input == "5":
        print("Veckostatistik")
        print(habit_manager.print_week_results())

    elif user_input == "6":
        print("Skippar dag")
        habit_manager.skip_day()

    elif user_input == "7":
        print("Avslutar...")
        break
    else:
        print("Välj mellan 1 och 7")
