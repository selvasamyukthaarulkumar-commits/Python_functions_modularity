def process_scores(students):
    averages = {}
    for name in students:
        avg = sum(students[name]) / len(students[name])
        averages[name] = round(avg, 2)
    return averages


def classify_grades(averages):
    classified = {}
    for name in averages:
        avg = averages[name]
       
        if avg >= 90:
            grade = "A"
        elif avg >= 75:
            grade = "B"
        elif avg >= 60:
            grade = "C"
        else:
            grade = "F"
       
        classified[name] = (avg, grade)
    return classified


def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
   
    total = len(classified)
    passed = 0
     
    for name in classified:
        avg, grade = classified[name]
       
        if avg >= passing_avg:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
       
        print(name, "| Avg:", avg, "| Grade:", grade, "| Status:", status)
   
    print("===============================")
    print("Total Students:", total)
    print("Passed:", passed)
    print("Failed:", total - passed)


# Main block
students = {
    "Alice": [85, 90, 84],
    "Bob": [60, 95, 72],
    "Clara": [95, 96, 98]
}

avg = process_scores(students)
classified = classify_grades(avg)
generate_report(classified) 
