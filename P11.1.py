from datetime import datetime

BASE_POINTS = 1000


def validate_points(points_str):
    """Validate that points are numeric, non-negative, and <= 1000."""
    try:
        points = int(points_str)
    except ValueError:
        return False, "Points must be numeric", None

    if points < 0:
        return False, "Points can not be negative", None

    if points > BASE_POINTS:
        return False, "Points must be between 0 and 1000", None

    return True, "", points


def get_letter_grade(points):
    """Return letter grade based on points."""
    if 900 <= points <= 1000:
        return "A"
    elif 800 <= points <= 899:
        return "B"
    elif 700 <= points <= 799:
        return "C"
    elif 600 <= points <= 699:
        return "D"
    else:
        return "F"


def main():
    # Open files
    in_file = open("points.txt", "r")
    grade_file = open("grades.txt", "w")
    error_file = open("error.txt", "w")

    start_time = datetime.now()
    print("Program started at", start_time)

    # Counters
    records_read = 0
    graded_records = 0
    error_records = 0
    count_A = count_B = count_C = count_D = count_F = 0

    # Read first record
    line = in_file.readline()

    # EOF loop
    while line != "":
        line = line.strip()

        if line != "":
            records_read += 1
            parts = line.split(",")

            if len(parts) != 3:
                error_file.write(line + ",Record format error\n")
                error_records += 1
            else:
                student_id = parts[0].strip()
                name = parts[1].strip()
                points_str = parts[2].strip()

                ok, message, points = validate_points(points_str)

                if not ok:
                    error_record = f"{student_id}, {name}, {points_str},{message}\n"
                    error_file.write(error_record)
                    error_records += 1
                else:
                    grade = get_letter_grade(points)

                    if grade == "A":
                        count_A += 1
                    elif grade == "B":
                        count_B += 1
                    elif grade == "C":
                        count_C += 1
                    elif grade == "D":
                        count_D += 1
                    else:
                        count_F += 1

                    graded_records += 1
                    grade_record = f"{student_id}, {name},{points},{grade}\n"
                    grade_file.write(grade_record)

        line = in_file.readline()

    # Close files
    in_file.close()
    grade_file.close()
    error_file.close()

    end_time = datetime.now()

    # Final report
    print("Number of records read:", records_read)
    print("Number of A's:", count_A)
    print("Number of B's:", count_B)
    print("Number of C's:", count_C)
    print("Number of D's:", count_D)
    print("Number of F's:", count_F)
    print("Number of graded records:", graded_records)
    print("Number of error records:", error_records)
    print("Program ended at", end_time)


main()
