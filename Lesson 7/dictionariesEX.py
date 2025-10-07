student = {
    "nume": "Rafa",
    "varsta": 23,
    "medie": 8.53
}
print(student)
print(student["nume"])
print(student["varsta"])
print(student["medie"])

print("beca" in student)
student.update({"beca": False})
print(student)

student["medie"] = 9.40
print(student)

print(student.keys())
print(student.values())
print(student.items())
