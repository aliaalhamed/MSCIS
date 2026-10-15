print("Student Records Mini App")
print("-------------------------------------------------\n")

print("Students Section: ")
StdNum = int(input("Enter the Number of Students: "))
Majors = {
    "Maths" :{
        "majorName" : "Mathematics",
        "level" : [1,2,3],
        "teacher" : "Omer Saeed"
    },
    "Arabic":{
        "majorName" : "Arabic Language",
        "level" : [2,3],
        "teacher" : "Fayroz Awad"
    },
    "Computer" :{
        "majorName" : "Compuetrs Skills",
                "level" : [1],
                "teacher" : "Alia Hamed"
    },
    "Science" :{
        "majorName" : "Science",
        "level" : [2,3],
        "teacher" : "Salem Ali"
    },
    "Isalmic":{
        "majorName" : "Islamic Culture",
        "level" : [1,2],
        "teacher" : "Sultan Khalid"
    },
    "English":{
        "majorName" : "English Language",
        "level" : [1,2],
        "teacher" : "Marwa Mohammed"
    }
}

students = []

"""record ={
    "Student" : students,
    "major" : Majors,
    "Gender" : students["gender"]
    }"""
records = []


for i in range(StdNum):
    print(f"----------------------- Enter Information of Student No {i+1} --------------------------" )
    x = input(f"Name: ")
    y = int(input(f"Year of Birth: "))
    g= int(input(f"Gender (1 for Male, 2 for Female): "))
    Student = { 
           "name" : x,
            "YOB" : y,
            "gender": ["Male", "Female"][g-1] 
    }
    students.append(Student)
    major_choice = input(f"Major: (Maths, Arabic, Computer, Science, Isalmic, English): ")
    major_level = int(input(f"Major Level: {Majors[major_choice]['level']} : "))
    record = {
        "Student" : Student,
        "major" : Majors[major_choice]
    }
    records.append(record)


    

print("-------------------------------------------------\n")
print("Student Records: ")
for i in range(StdNum):
    print(f"----------------------- Student No {i+1} --------------------------" )
    print(f"Name: {records[i]['Student']['name']}")
    print(f"Year of Birth: {records[i]['Student']['YOB']}")
    print(f"Gender: {records[i]['Student']['gender']}")
    print(f"Major: {records[i]['major']['majorName']}")
    print(f"Teacher: {records[i]['major']['teacher']}")
    print(f"Level of Study: {records[i]['major']['level']}")
print("-------------------------------------------------\n")

# Search for a student

std = input("Enter the name to serach: ")
