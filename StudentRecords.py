# PART 1: Create a dictionary of student records
class_records = {
    "stu1": {"name": "Aarav", "class": "VI", "subject": "history, math, biology"},
    "stu2": {"name": "Rohan", "class": "VI", "subject": "history, math, biology"},
    "stu3": {"name": "Aarav", "class": "VI", "subject": "history, math, biology"},
    "stu4": {"name": "Meera", "class": "VI", "subject": "history, robotics, math"}
}
 
print("Original Student Records:")
print(class_records)
 
# PART 2: Access values from the dictionary
print("")
print("Details of stu1:")
print(class_records.get("stu1", "Not Found"))
 
print("")
print("Details of stu5:")
print(class_records.get("stu5", "Not Found"))
 
# PART 3: Add a new student record
class_records["stu5"] = {
    "name": "Diya",
    "class": "VI",
    "subject": "history, music, biology"
}
 
print("")
print("After adding stu5:")
print(class_records)
 
# PART 4: Update an existing student record
class_records["stu2"]["subject"] = "history, math, robotics"
 
print("")
print("After updating stu2 subject:")
print(class_records["stu2"])
 
# PART 5: Remove duplicate student records
filtered_records = {}
checked_list = []
 
for stu_id, info in class_records.items():
    record_key = (info["name"], info["class"], info["subject"])
 
    if record_key not in checked_list:
        checked_list.append(record_key)
        filtered_records[stu_id] = info
 
class_records = filtered_records
 
print("")
print("After removing duplicate records:")
print(class_records)
 
# PART 6: Remove one student record using pop()
deleted_student = class_records.pop("stu4", "Student not found")
 
print("")
print("Removed student:")
print(deleted_student)
 
# PART 7: Check the dictionary's length
print("")
print("Total student records left:", len(class_records))
 
# PART 8: Iterate through the dictionary
print("")
print("===== FINAL STUDENT SUBJECT RECORDS =====")
 
for stu_id, info in class_records.items():
    print(stu_id, ":", info)
 
print("==========================================")
