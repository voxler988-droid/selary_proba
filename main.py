from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
import emoji

def main():
    current_date=datetime.now().strftime('%Y-%m-%d' '%H-%M-%S')
    print(f"Текущая дата и время: {current_date}")

    calculate_salary()
    get_employees()
    print(emoji.emojize("Программа завершена :fire:"))

if __name__ == '__main__':
    main()
