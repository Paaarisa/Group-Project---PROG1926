#---Parisa---
# ---not done yet just summarizing the code---
#js explaining whats goin on here: 
# Define the function that updates an existing student record
def update_record():
# Ask the user for the ID of the student they want to update
    student_id = read_student_id()
# Load the saved student records into a list.
    records = read_records()
 #check week 10 slideshow lists. Find the position of the student with that ID in the list
    index = find_record_index(records, student_id)

    if index is None:
        print(f"Student ID {student_id} was not found.")
        return

    print("\nCurrent record")
    print_student(records[index])
    print("\nEnter the new details, including any values you want to keep.")

    records[index] = read_student_details(student_id)
    save_records(records)
    print("Student updated successfully.")

    #please add or edit if i've missed anything