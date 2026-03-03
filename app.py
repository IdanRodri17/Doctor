# app.py — Main CLI menu (entry point)
# Uses dictionary dispatch pattern — no elif chains!

from crud.departments import *
from crud.doctors import *
from crud.patients import *
from crud.appointments import *
from queries import (
    q1_doctor_with_schedule,
    q2_department_doctors,
    q3_patient_history,
    q4_busiest_doctors,
    q5_department_load,
)
from seed import seed_database


# ══════════════════════════════════════════
#   GENERIC MENU BUILDER (Higher-Order Function)
# ══════════════════════════════════════════


def make_menu(title, options):
    """
    Generic menu builder — reusable for ANY entity.

    Args:
        title: Menu header text
        options: Dict mapping choice keys to (label, function) tuples

    Returns:
        A menu function that can be called to run the menu loop.

    This is a higher-order function: it returns a function.
    Functions are first-class objects in Python, so we store
    them in a dictionary and call them dynamically.
    """

    def menu():
        while True:
            print(f"\n── {title} ──")
            for key, (label, _) in options.items():
                if key == "0":
                    continue
                print(f"  {key}. {label}")
            print("  0. Back")

            choice = input("  > ")
            if choice == "0":
                break
            elif choice in options:
                options[choice][1]()
            else:
                print("  ⚠ Invalid option")

    return menu


# ══════════════════════════════════════════
#   SUB-MENUS (built with make_menu)
# ══════════════════════════════════════════

departments_menu = make_menu(
    "🏛️ Departments",
    {
        "1": ("Create", create_department),
        "2": ("List All", list_departments),
        "3": ("Get by ID", get_department_by_id),
        "4": ("Update", update_department),
        "5": ("Delete", delete_department),
        "0": ("Back", None),
    },
)

doctors_menu = make_menu(
    "👨‍⚕️ Doctors",
    {
        "1": ("Create", create_doctor),
        "2": ("List All", list_doctors),
        "3": ("Get by ID", get_doctor_by_id),
        "4": ("Update", update_doctor),
        "5": ("Delete", delete_doctor),
        "0": ("Back", None),
    },
)

patients_menu = make_menu(
    "🧑 Patients",
    {
        "1": ("Create", create_patient),
        "2": ("List All", list_patients),
        "3": ("Get by ID", get_patient_by_id),
        "4": ("Update", update_patient),
        "5": ("Delete", delete_patient),
        "0": ("Back", None),
    },
)

appointments_menu = make_menu(
    "📅 Appointments",
    {
        "1": ("Create", create_appointment),
        "2": ("List All", list_appointments),
        "3": ("Get by ID", get_appointment_by_id),
        "4": ("Update", update_appointment),
        "5": ("Delete", delete_appointment),
        "0": ("Back", None),
    },
)

business_reports_menu = make_menu(
    "📊 Business Reports",
    {
        "1": ("Doctor profiles + schedules  (1:1 JOIN)", q1_doctor_with_schedule),
        "2": ("Department staff list        (1:N JOIN)", q2_department_doctors),
        "3": ("Patient visit history        (N:M JOIN)", q3_patient_history),
        "4": ("Busiest doctors             (GROUP BY)", q4_busiest_doctors),
        "5": ("Department load analysis    (GROUP BY)", q5_department_load),
        "0": ("Back", None),
    },
)


# ══════════════════════════════════════════
#   MAIN MENU
# ══════════════════════════════════════════


def print_main_menu():
    print(
        """
╔══════════════════════════════════════════╗
║  🏥  DocTor — Hospital Management        ║
╠══════════════════════════════════════════╣
║                                          ║
║  1. 🏛️  Manage Departments               ║
║  2. 👨‍⚕️  Manage Doctors                   ║
║  3. 🧑  Manage Patients                  ║
║  4. 📅  Manage Appointments              ║
║  5. 📊  Business Reports                 ║
║  6. 🌱  Seed Database                    ║
║  0. Exit                                 ║
║                                          ║
╚══════════════════════════════════════════╝"""
    )


def main():
    # Main menu also uses dictionary dispatch!
    main_options = {
        "1": ("Manage Departments", departments_menu),
        "2": ("Manage Doctors", doctors_menu),
        "3": ("Manage Patients", patients_menu),
        "4": ("Manage Appointments", appointments_menu),
        "5": ("Business Reports", business_reports_menu),
    }

    while True:
        print_main_menu()
        choice = input("  > Choose an option: ")

        if choice == "0":
            print("\n  Goodbye! 👋")
            break
        elif choice == "6":
            confirm = input("  ⚠ This will RESET the database. Continue? (y/n): ")
            if confirm.lower() == "y":
                seed_database()
        elif choice in main_options:
            main_options[choice][1]()
        else:
            print("  ⚠ Invalid option, try again")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Goodbye! 👋")
