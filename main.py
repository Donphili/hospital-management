from database import initialize_db
import patient
import doctor
import appointment


def patient_menu():
    while True:
        print("\n--- Patient Menu ---")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Update Patient")
        print("4. Delete Patient")
        print("5. Back to Main Menu")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            disease = input("Disease/Condition: ")
            phone = input("Phone: ")
            patient.add_patient(name, age, gender, disease, phone)
        elif choice == "2":
            patient.view_patients()
        elif choice == "3":
            pid = int(input("Patient ID to update: "))
            field = input("Field to update (name/age/gender/disease/phone): ")
            value = input("New value: ")
            patient.update_patient(pid, field, value)
        elif choice == "4":
            pid = int(input("Patient ID to delete: "))
            patient.delete_patient(pid)
        elif choice == "5":
            break
        else:
            print("Invalid option.")


def doctor_menu():
    while True:
        print("\n--- Doctor Menu ---")
        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Delete Doctor")
        print("4. Back to Main Menu")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Name: ")
            specialization = input("Specialization: ")
            phone = input("Phone: ")
            doctor.add_doctor(name, specialization, phone)
        elif choice == "2":
            doctor.view_doctors()
        elif choice == "3":
            did = int(input("Doctor ID to delete: "))
            doctor.delete_doctor(did)
        elif choice == "4":
            break
        else:
            print("Invalid option.")


def appointment_menu():
    while True:
        print("\n--- Appointment Menu ---")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Cancel Appointment")
        print("4. Back to Main Menu")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            pid = int(input("Patient ID: "))
            did = int(input("Doctor ID: "))
            date = input("Date (YYYY-MM-DD): ")
            time = input("Time (HH:MM): ")
            appointment.book_appointment(pid, did, date, time)
        elif choice == "2":
            appointment.view_appointments()
        elif choice == "3":
            aid = int(input("Appointment ID to cancel: "))
            appointment.cancel_appointment(aid)
        elif choice == "4":
            break
        else:
            print("Invalid option.")


def main():
    initialize_db()
    while True:
        print("\n===== Hospital Management System =====")
        print("1. Patient Management")
        print("2. Doctor Management")
        print("3. Appointment Management")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            patient_menu()
        elif choice == "2":
            doctor_menu()
        elif choice == "3":
            appointment_menu()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()