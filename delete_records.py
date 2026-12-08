def delete_records():
    student_id = input("Enter the student ID: ")
    records = read_records()
    index = find_record_index(records, student_id)

    if index is None:
        print(f"Student ID {student_id} was not found.")
        return

    del records[index]
    save_records(records)
    print("Student ID deleted successfully.")
