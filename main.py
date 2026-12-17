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

    #print(f"\n{habit_manager.print_habits()}")
    print(f"\n{habit_manager.print_finished_habits()}")

mood_log = MoodLog()
habit_manager = HabitManager(mood_log)

ui.label("Habit Tracker").classes("self-center text-2xl")

with ui.row().classes("w-full no-wrap"):
    #Huvudinnehåll
    with ui.column().classes("flex-grow h-screen overflow-y-auto p-1 items-center"):
        with ui.row().style("width: 100%; background-color: lightblue; height: 100%; justify-items: center; padding: 1rem;"):
            #Dagliga vanor
            with ui.element("div").style("width: 49%; height: 100%; background-color: darkgray; padding: 1rem; font-size: 1.3rem"):
                ui.label("Dagliga Vanor").style("padding: 0.5rem; font-size: 1.5rem")

                with ui.scroll_area().style("height: 40%; background-color: white"):
                    for habit in habit_manager.get_daily_habits():
                        with ui.card().style("width: 100%; font-size: 1.3rem"):
                            with ui.row().classes("w-full justify-between"):
                                with ui.row():
                                    ui.label(f"{habit[0]}")
                                    ui.label(f"{habit[1]}")
                                ui.label(f"{habit[2]}")

                # with ui.scroll_area().style("height: 40%; background-color: white; margin-top: 1rem"):
                #     for habit in habit_manager.get_daily_habits():
                #         with ui.card().style("width: 100%; font-size: 1.3rem"):
                #             with ui.row().classes("w-full justify-between"):
                #                 with ui.row():
                #                     ui.label(f"{habit[0]}")
                #                     ui.label(f"{habit[1]}")
                #                 ui.label(f"{habit[2]}")

            #Veckomål
            with ui.element("div").style("width: 49%; height: 100%; background-color: darkgray; padding: 1rem; font-size: 1.3rem"):
                with ui.row().classes("justify-between"):
                    ui.label("Veckomål").style("padding: 0.5rem; font-size: 1.5rem")
                    ui.button("Veckostatistik")

                with ui.scroll_area().style("height: 40%; background-color: white"):
                    for habit in habit_manager.get_weekly_habits():
                        with ui.card().style("width: 100%; font-size: 1.3rem"):
                            with ui.row().classes("w-full justify-between"):
                                with ui.row():
                                    ui.label(f"{habit[0]}")
                                    ui.label(f"{habit[1]}")




    #Sidebar
    with ui.column().style("width: 30%; height: 100vh; background-color: lightgray; padding: 1rem; flex-shrink: 0; justify-items: center;"):
        with ui.element("div").style("padding: 1rem; background-color: white; width: 98%;"):
            with ui.row().classes("justify-between"):
                ui.label(f"{habit_manager.day_name} Vecka {(habit_manager.week % 52) + 1}").style("font-size: 1.5rem")
                ui.button("Skippa dag")

        with ui.element("div").style("padding: 1rem; background-color: white; width: 98%;"):
            with ui.row().classes("items-stretch"):
                ui.button("Lägg till vana").style("flex: 1")
                ui.button("Logga dagens humör").style("flex: 1")

        with ui.element("div").style("padding: 1rem; background-color: white; width: 98%;"):
            ui.label(f"Dagens humör: {mood_log.day_mood["number"]} {mood_log.day_mood["emoji"]} {mood_log.day_mood["comment"]}").style("font-size: 1.3rem; text-align: center")

        with ui.element("div").style("padding: 1rem; background-color: white; width: 98%; text-align: center; font-size: 1.3rem"):
            ui.label(f"Genomsnittligt humör: {mood_log.average_mood()}")
            ui.label(f"{mood_log.days_logged} dagar loggade")




# while True:
#     show_menu()
#     user_input = input("\nVälj alternativ (1-8): ").strip()

#     if user_input == "1":
#         habit_name = input("Namn på vana (T.ex. Dricka 2L vatten): ").strip()
#         habit_count = input("Hur många gånger det ska gå att checka in vanan (T.ex. 2) (1-100): ").strip()
#         habit_type = input("Vilken typ av vana (daily eller weekly): ").strip()
#         print(habit_manager.add_habit(habit_name, habit_count, habit_type))

#     elif user_input == "2":
#         habit_name = input("Namn på vana att checka in: ").strip()
#         print(habit_manager.check_in_habit(habit_name))
            

#     elif user_input == "3":
#         habit_name = input("Vilken vana vill du redigera?: ").strip()
#         print("\n1. Ändra namn")
#         print("2. Ändra antal incheckningar som behövs")
#         alternative = input("\nVälj alternativ (1-2): ")

#         if alternative == "1":
#             new_name = input("Ändra namn till: ").strip()
#             print(habit_manager.edit_habit(habit_name, alternative, new_name))
#         elif alternative == "2":
#             new_count = input("Ändra antal incheckningar som behövs till: ").strip()
#             print(habit_manager.edit_habit(habit_name, alternative, new_count))
#         else:
#             print("Välj mellan 1 och 2")


#     elif user_input == "4":
#         habit_name = input("Vilken vana vill du ta bort?: ").strip()
#         print(habit_manager.remove_habit(habit_name))

#     elif user_input == "5":
#         print("Veckostatistik")
#         print(habit_manager.print_week_results())

#     elif user_input == "6":
#         mood_number = input("Hur var ditt humör idag (1-5)?: ").strip()
#         mood_comment = input("Kommentar: ").strip()
#         print(mood_log.log_mood(mood_number, mood_comment))
#         habit_manager.save()

#     elif user_input == "7":
#         print("Skippar dag")
#         habit_manager.skip_day()
#         mood_log.skip_day()

#     elif user_input == "8":
#         print("Avslutar...")
#         break

#     else:
#         print("Välj mellan 1 och 8")

#habit_manager.save()


ui.run()