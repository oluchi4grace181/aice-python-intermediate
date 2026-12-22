import datetime
import my_utils


def generate_report():
    print("=" * 40)
    print("       PYTHON STUDENT REPORT")
    print("=" * 40)

    print("Message:", my_utils.GREETING)
    print("Student:", my_utils.greet_user("Student"))

    total = my_utils.add_numbers(20, 30)
    print("Total score:", total)

    product = my_utils.multiply_numbers(5, 10)
    print("Calculation result:", product)

    today = datetime.datetime.now()
    print("Report date:", today.strftime("%d %B %Y"))
    print("=" * 40)


if __name__ == "__main__":
    generate_report()
