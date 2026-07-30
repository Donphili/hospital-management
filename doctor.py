from database import get_connection


def add_doctor(name, specialization, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO doctors (name, specialization, phone) VALUES (?, ?, ?)",
        (name, specialization, phone)
    )
    conn.commit()
    conn.close()
    print(f"Doctor '{name}' added successfully.")


def view_doctors():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM doctors")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No doctors found.")
        return

    print("\n--- Doctors ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Specialization: {row[2]} | Phone: {row[3]}")


def delete_doctor(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM doctors WHERE id = ?", (doctor_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted:
        print(f"Doctor ID {doctor_id} deleted.")
    else:
        print(f"No doctor found with ID {doctor_id}.")