def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)


def track_performance(students):
    averages = {name: calculate_average(marks) for name, marks in students.items()}
    top = max(averages, key=averages.get)
    return averages, top


students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}

avg, top_student = track_performance(students)

print("Average Marks:", avg)
print("Top Performer:", top_student)