marks = {
        "Astha": 78,
        "Dimple":69,
        "Mohan":85

}
#DICTIONARY METHODS

print(marks.items())
print(marks.get("Mohan"))
print(marks.keys())
print(marks.values())
(marks.update({"Rohan":85,"Nilam": 55,"Sheela":63}))
print(marks)
marks.pop("Mohan")
print(marks)
marks.popitem()
print(marks)
print(marks.copy())
print(marks.clear())