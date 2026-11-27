
from student import student_details

def test_student_name():
    s = student_details("Rahul", "01FE25BCA001",
                        "KLE College", "Hubli", "rahul@gmail.com")
    assert s["name"] == "Rahul"

def test_student_usn():
    s = student_details("Rahul", "01FE25BCA001",
                        "KLE College", "Hubli", "rahul@gmail.com")
    assert s["usn"] == "01FE25BCA001"

def test_college_name():
    s = student_details("Rahul", "01FE25BCA001",
                        "KLE College", "Hubli", "rahul@gmail.com")
    assert s["college"] == "KLE College"

def test_student_city():
    s = student_details("Rahul", "01FE25BCA001",
                        "KLE College", "Hubli", "rahul@gmail.com")
    assert s["city"] == "Hubli"

def test_student_email():
    s = student_details("Rahul", "01FE25BCA001",
                        "KLE College", "Hubli", "rahul@gmail.com")
    assert s["email"] == "rahul@gmail.com"
