from application.salary import *
from application.db.people import *
from datetime import datetime
import emoji

if __name__ == '__main__':
    print(emoji.emojize(f"Дата запуска dirty_main: {datetime.now().strftime('%Y-%m-%d')}:fire:"))

    calculate_salary()
    get_employees()
