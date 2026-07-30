from database import get_connection


def add_patient(name, age, gender, disease, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO patients (name, age, gender, disease, phone) VALUES (?, ?, ?, ?, ?)",
        (name, age, gender, disease, phone)
    )
    conn.commit()
    conn.close()
    print(f"Patient '{name}' added successfully.")


def view_patients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No patients found.")
        return

    print("\n--- Patients ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Gender: {row[3]} | Disease: {row[4]} | Phone: {row[5]}")


def update_patient(patient_id, field, new_value):
    valid_fields = {"name", "age", "gender", "disease", "phone"}
    if field not in valid_fields:
        print(f"Invalid field. Choose from: {valid_fields}")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"UPDATE patients SET {field} = ? WHERE id = ?", (new_value, patient_id))
    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated:
        print(f"Patient ID {patient_id} updated.")
    else:
        print(f"No patient found with ID {patient_id}.")


def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted:
        print(f"Patient ID {patient_id} deleted.")
    else:
        print(f"No patient found with ID {patient_id}.")