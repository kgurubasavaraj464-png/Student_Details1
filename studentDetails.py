
import sys

def student_details(name, usn, college, city, email):
    return student_details

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: python student.py name usn college city email")
        sys.exit(1)

    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]
    email = sys.argv[5]

    student = student_details(name, usn, college, city, email)

    print("Student Details")
    print("Name:", student["name"])
    print("USN:", student["usn"])
    print("College:", student["college"])
    print("City:", student["city"])
    print("Email ID:", student["email"])
