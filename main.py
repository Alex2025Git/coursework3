
from src.hh_api import HeadHunterAPI
from src.work_db import DBManager

def main():
    # список организаций
    emp_id_list = [3144945, 9498120, 9065220, 4357678, 961519, 3809754, 955808, 2223982, 1968678, 999442]

    print("Добро пожаловать! Запущен сервис по получению данных организаций и их вакансий.\n")

    print("Идет получение данные...")
    # получаем данные по списоку организаций через API
    hh_api = HeadHunterAPI(emp_id_list)

    #Подключаемся к БД
    db_emp_and_vac = DBManager()


    print("Идет обработка данных...")

    # Создание базы данных
    db_emp_and_vac.create_db()

    # Создание таблицы employers
    db_emp_and_vac.create_table_in_bd(
        'employers',
        ['id INT PRIMARY KEY', 'emp_name VARCHAR UNIQUE NOT NULL', 'open_vacancies INT NOT NULL']
    )

    # Создание таблицы vacancies
    db_emp_and_vac.create_table_in_bd(
        'vacancies',
        [
            'id INT PRIMARY KEY',
            'name VARCHAR NOT NULL',
            'emp_name VARCHAR REFERENCES employers(emp_name) NOT NULL',
            'salary INT NOT NULL',
            'link text NOT NULL'
        ]
    )

    # Заполнение таблицы employers данными
    db_emp_and_vac.fill_table_data(
        'employers',
        hh_api.get_employers()
    )

    # Заполнение таблицы vacancies данными
    db_emp_and_vac.fill_table_data(
        'vacancies',
        hh_api.get_vacancies()
    )
    print("Данные сформированы!")

    while True:
        user_choice = input(
                "\nВыберите необходимый пункт:\n"
                "1. Вывести список всех компаний и количество вакансий у каждой компании.\n"
                "2. Вывести список всех вакансий.\n"
                "3. Вывести среднюю зарплату по вакансиям.\n"
                "4. Вывести список всех вакансий, у которых зарплата выше средней. \n"
                "5. Поиск вакансий по ключевым словам. \n"
                "6. Выход\n"
                "Ввод: "
        )

        if user_choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Не найден выбранный пункт. Пожалуйста, повторите выбор.")
            continue
        elif user_choice == "1":
            db_emp_and_vac.get_companies_and_vacancies_count()
            continue
        elif user_choice == "2":
            db_emp_and_vac.get_all_vacancies()
            continue
        elif user_choice == "3":
            db_emp_and_vac.get_avg_salary()
            continue
        elif user_choice == "4":
            db_emp_and_vac.get_vacancies_with_higher_salary()
            continue
        elif user_choice == "5":
            words_list = input("Введите слова для поиска через запятую: ").split(',')
            db_emp_and_vac.get_vacancies_with_keyword(words_list)
            continue
        elif user_choice == "6":
            print("\nРабота с сервисом завершена! \nХорошего Вам дня!")
            break

if __name__ == "__main__":
    main()
