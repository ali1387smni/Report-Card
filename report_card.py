
# Report Card Project


def is_name_valid(name):
    text = name.strip()
    text = text.replace(" ", "")

    return text != "" and text.isalpha()


def read_name(prompt):
    while True:
        name = input(prompt).strip()

        if is_name_valid(name):
            return name.title()
        else:
            print("Invalid name. Please try again.")


def read_score(prompt):
    while True:
        score = input(prompt).strip()

        if score.isdecimal():
            score = int(score)

            if 0 <= score <= 20:
                return score

        print("Invalid score. Please enter a number between 0 and 20.")


def average(s1, s2, s3):
    result = (s1 + s2 + s3) / 3
    return round(result, 2)


def grade(avg):
    if avg >= 17:
        return "A"
    elif avg >= 14:
        return "B"
    elif avg >= 10:
        return "C"
    else:
        return "F"


def class_average(total_score, student_count):
    return round(total_score / (student_count * 3), 2)


def print_report(report):
    print("\n" + "=" * 45)
    print("Name             Average       Grade")
    print("-" * 45)
    print(report, end="")
    print("=" * 45)


def print_statistics(student_count, total_score, passed_count,
                     best_name, avg_best, a_count, b_count,
                     c_count, f_count):

    print("Total students:", student_count)
    print("Class average:", class_average(total_score, student_count))
    print("Best student:", best_name)
    print("Best average:", f"{avg_best:.2f}")
    print("Passed students:", passed_count)

    print("-" * 45)
    print("Grade A:", a_count)
    print("Grade B:", b_count)
    print("Grade C:", c_count)
    print("Grade F:", f_count)


def main():
    report = ""
    student_count = 0
    total_score = 0
    passed_count = 0

    a_count = 0
    b_count = 0
    c_count = 0
    f_count = 0

    avg_best = -1
    best_name = ""

    while True:
        name = read_name("Enter student name (or End): ")

        if name == "End":
            break

        s1 = read_score("Enter Score 1: ")
        s2 = read_score("Enter Score 2: ")
        s3 = read_score("Enter Score 3: ")

        avg = average(s1, s2, s3)
        letter = grade(avg)

        report += f"{name:<16} {avg:<12} {letter}\n"

        student_count += 1
        total_score += s1 + s2 + s3

        if avg >= 10:
            passed_count += 1

        if letter == "A":
            a_count += 1
        elif letter == "B":
            b_count += 1
        elif letter == "C":
            c_count += 1
        elif letter == "F":
            f_count += 1

        if avg > avg_best:
            avg_best = avg
            best_name = name

    if student_count == 0:
        print("No students were recorded.")

    else:
        print_report(report)

        print_statistics(
            student_count, total_score, passed_count,
            best_name, avg_best, a_count, b_count,
            c_count, f_count
        )


main()
