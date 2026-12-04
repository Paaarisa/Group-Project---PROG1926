#---Parisa---
# so basically this is a function that searches for a student record by their ID
# i used 'def' this is what we use to define a function in python
# it first prompts the user to enter the ID of the student they want to search for
# Then, it reads the saved student records into a list and checks if the student with that ID exists in the list 
# If the student is found, it prints their details; otherwise, it informs the user that the student was not found
# search by ID function
def search_by_id():
    student_id = read_student_id()
    records = read_records()
    index = find_record_index(records, student_id)

    if index is None:
        print(f"Student ID {student_id} was not found.")
        return

    print_student(records[index]) 

   