from models import *

def show_menu():
    print("\nMeny")
    print("1. Lägg till vana")
    print("2. Checka in vana")
    print("3. Visa veckostatistik")
    print("4. Skippa dag")
    print("5. Avsluta")

    print(f"Dag: {habit_manager.day} {habit_manager.day_name} Vecka {habit_manager.week}")

    print(f"\n{habit_manager.print_habits()}")
    print(f"\n{habit_manager.print_finished_habits()}")


habit_manager = HabitManager()

while True:
    show_menu()
    user_input = input("\nVälj alternativ (1-3): ")

    if user_input == "1":
        habit_name = input("Namn på vana (T.ex. Dricka 2L vatten): ")
        habit_count = input("Hur många gånger det ska gå att checka in vanan (T.ex. 2) (1-100): ")
        habit_type = input("Vilken typ av vana (daily eller weekly): ")
        if habit_manager.add_habit(habit_name, habit_count, habit_type):
            print("Du har lagt till vanan")
        else:
            print("Se till att du skriver rätt")

    elif user_input == "2":
        habit_name = input("Namn på vana att checka in: ")
        if habit_manager.check_in_habit(habit_name):
            print("\nDu har checkat in vanan")
        else:
            print("\nVanan finns inte")
            
    elif user_input == "3":
        print("Veckostatistik")
        habit_manager.print_week_results()

    elif user_input == "4":
        print("Skippar dag")
        habit_manager.skip_day()

    elif user_input == "5":
        print("Avslutar...")
        break
    else:
        print("Välj mellan 1 och 3")
