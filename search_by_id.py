# search by id function 
def search_by_id():
    student_id = read_student_id()
    records = read_records()
    index = find_record_index(records, student_id)

    if index is None:
        print(f"Student ID {student_id} was not found.")
        return

    print_student(records[index]) 
    xfggfghh
    jsojdkdk