def date_to_day_converter(day: int, month: int, year: int) -> str:

    def is_leap_year(year: int) -> bool:
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    def get_month_code(month: int, year: int) -> int:
        month_codes = [0, 3, 3, 6, 1, 4, 6, 2, 5, 0, 3, 5]
        code = month_codes[month - 1]

        if is_leap_year(year):
            if month == 1:
                code = 6
            elif month == 2:
                code = 2

        return code

    def get_year_code(year: int) -> int:
        last_two_digits = year % 100
        return (last_two_digits + last_two_digits // 4) % 7

    def get_century_code(year: int) -> int:
        century = year // 100
        century_codes = [6, 4, 2, 0]
        return century_codes[century % 4]

    def get_day_name(index: int) -> str:
        days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        return days[index % 7]

    if month < 1 or month > 12:
        return "Error: Invalid month (must be 1–12)"

    if day < 1 or day > 31:
        return "Error: Invalid day (must be 1–31)"

    days_in_month = [31, 29 if is_leap_year(year) else 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]

    if day > days_in_month[month - 1]:
        return "Error: Invalid date for given month"

    total = (
        get_month_code(month, year)
        + get_year_code(year)
        + get_century_code(year)
        + day
    )

    return get_day_name(total)


if __name__ == "__main__":
    try:
        user_input = input("Enter date (DD/MM/YYYY): ").strip()
        day, month, year = map(int, user_input.split("/"))
        result = date_to_day_converter(day, month, year)
        print("Day:", result)
    except ValueError:
        print("Error: Please enter date in correct format DD/MM/YYYY")