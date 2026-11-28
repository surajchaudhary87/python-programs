
from datetime import date, datetime


def calculate_age(birth_date):
    today = date.today()

    if birth_date > today:
        raise ValueError("Birth date cannot be in the future.")

    age = today.year - birth_date.year

    # Reduce age if birthday has not occurred this year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def main():
    print("===== AGE CALCULATOR =====")

    date_input = input("Enter your date of birth (DD-MM-YYYY): ")

    try:
        birth_datetime = datetime.strptime(
            date_input, "%d-%m-%Y"
        )

        birth_date = birth_datetime.date()

        age = calculate_age(birth_date)

        print("\nDate of Birth:", birth_date.strftime("%d-%m-%Y"))
        print("Current Date:", date.today())
        print("Your Age:", age, "years")

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
