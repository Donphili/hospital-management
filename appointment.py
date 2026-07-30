from database import get_connection


def book_appointment(patient_id, doctor_id, date, time):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM patients WHERE id = ?", (patient_id,))
    if not cursor.fetchone():
        print(f"No patient found with ID {patient_id}.")
        conn.close()
        return

    cursor.execute("SELECT id FROM doctors WHERE id = ?", (doctor_id,))
    if not cursor.fetchone():
        print(f"No doctor found with ID {doctor_id}.")
        conn.close()
        return

    cursor.execute(
        "INSERT INTO appointments (patient_id, doctor_id, date, time) VALUES (?, ?, ?, ?)",
        (patient_id, doctor_id, date, time)
    )
    conn.commit()
    conn.close()
    print("Appointment booked successfully.")


def view_appointments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT appointments.id, patients.name, doctors.name, appointments.date,
               appointments.time, appointments.status
        FROM appointments
        JOIN patients ON appointments.patient_id = patients.id
        JOIN doctors ON appointments.doctor_id = doctors.id
    """)
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No appointments found.")
        return

    print("\n--- Appointments ---")
    for row in rows:
        print(f"ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Date: {row[3]} | Time: {row[4]} | Status: {row[5]}")


def cancel_appointment(appointment_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE appointments SET status = 'Cancelled' WHERE id = ?", (appointment_id,))
    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated:
        print(f"Appointment ID {appointment_id} cancelled.")
    else:
        print(f"No appointment found with ID {appointment_id}.")