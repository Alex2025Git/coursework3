import os
from abc import ABC, abstractmethod

import psycopg2
from dotenv import load_dotenv
from psycopg2.errors import InvalidCatalogName

load_dotenv()


class FunctionsDB(ABC):
    """Базовый класс, для работы с базой данных"""

    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def create_db(self):
        pass

    @abstractmethod
    def create_table_in_bd(self, table_name: str, column: list):
        pass

    @abstractmethod
    def fill_table_data(self, table_name: str, data: list):
        pass

    @abstractmethod
    def get_companies_and_vacancies_count(self):
        pass

    @abstractmethod
    def get_all_vacancies(self):
        pass

    @abstractmethod
    def get_avg_salary(self):
        pass

    @abstractmethod
    def get_vacancies_with_higher_salary(self):
        pass

    @abstractmethod
    def get_vacancies_with_keyword(self, search_words: list):
        pass


class DBManager(FunctionsDB, ABC):
    """Класс для работы с базой данных"""

    def __init__(self):
        """Создает объект класса"""
        self.__name_db = os.getenv("NAME_BD")
        self.__user_db = os.getenv("USER_BD")
        self.__password_db = os.getenv("PASSWORD_BD")
        self.__host_db = os.getenv("HOST_BD")
        self.__port_db = os.getenv("PORT_BD")
        self.__new_name_db = os.getenv("NEW_NAME_DB")
        #

    # "NAME": os.getenv("NAME_BD"),
    # "USER": os.getenv("USER_BD"),
    # "PASSWORD": os.getenv("PASSWORD_BD"),
    # "HOST": os.getenv("HOST_BD"),
    # "PORT": os.getenv("PORT_BD"),

    def create_db(self) -> None:
        """Создает базу данных"""

        conn = psycopg2.connect(
            dbname=self.__name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        conn.autocommit = True
        cur = conn.cursor()

        try:
            cur.execute(f"DROP DATABASE {self.__new_name_db}")
        except InvalidCatalogName:
            print("Ошибка при удалении указанной базы. База данных не найдена.")
        cur.execute(f"CREATE DATABASE {self.__new_name_db}")

        cur.close()
        conn.close()

    def create_table_in_bd(self, table_name: str, column: list) -> None:
        """Создает таблицу в базе данных"""

        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            cur.execute(f"""CREATE TABLE {table_name} ({','.join(column)})""")

        conn.commit()
        conn.close()

    def fill_table_data(self, table_name: str, data: list) -> None:
        """Наполняет таблицу данными"""

        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            query = f"""
             SELECT column_name
             FROM information_schema.columns
             WHERE table_name = '{table_name}'
             ORDER BY ordinal_position;
            """

            cur.execute(query)
            columns_name = [row[0] for row in cur.fetchall()]

        with conn.cursor() as cur:
            for next_data in data:
                cur.execute(
                    f"""
                    INSERT INTO {table_name} ({','.join(columns_name)})
                    VALUES ({','.join(['%s'] * len(columns_name))})
                    """,
                    next_data,
                )

        conn.commit()
        conn.close()

    def get_companies_and_vacancies_count(self) -> None:
        """Получает список всех компаний и количество вакансий у каждой компании"""

        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT DISTINCT emp_name, open_vacancies FROM employers
                INNER JOIN vacancies USING(emp_name)
                """
            )

            rows = cur.fetchall()
        conn.close()

        for row in rows:
            print(f"Компания {row[0]}, открытых вакансий - {row[1]} шт.")

    def get_all_vacancies(self) -> None:
        """Получает список всех вакансий"""

        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT name, emp_name, salary, link FROM employers
                INNER JOIN vacancies USING(emp_name)
                """
            )

            rows = cur.fetchall()

        conn.close()

        for row in rows:
            print(
                f"Название вакансии <{row[0]}>, название организации <{row[1]}>, "
                f"з/п - {row[2]}, ссылка на вакансию - {row[3]}"
            )

    def get_avg_salary(self) -> None:
        """Получает среднюю зарплату по вакансиям"""

        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            cur.execute("""SELECT AVG(salary) from vacancies""")

            result = cur.fetchall()

        conn.close()

        print(round(result[0][0], 0))

    def get_vacancies_with_higher_salary(self) -> None:
        """Получает список всех вакансий, у которых зарплата выше средней"""
        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT name, emp_name, salary, link from employers
                INNER JOIN vacancies USING(emp_name)
                WHERE salary > (SELECT AVG(salary) from vacancies)
                """
            )

            rows = cur.fetchall()

        conn.close()

        for row in rows:
            print(
                f"Название вакансии <{row[0]}>, название организации <{row[1]}>, "
                f"з/п - {row[2]}, ссылка на вакансию - {row[3]}"
            )

    def get_vacancies_with_keyword(self, search_words: list) -> None:
        """Получает список всех вакансий, в названии которых содержатся переданные слова"""
        conn = psycopg2.connect(
            dbname=self.__new_name_db,
            host=self.__host_db,
            user=self.__user_db,
            password=self.__password_db,
            port=self.__port_db,
        )
        for word in search_words:
            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    SELECT name, emp_name, salary, link from employers
                    INNER JOIN vacancies USING(emp_name)
                    WHERE name LIKE '%{word.strip()}%'
                    """
                )

                rows = cur.fetchall()
                if rows:
                    for row in rows:
                        print(
                            f"Название вакансии <{row[0]}>, название организации <{row[1]}>, "
                            f"з/п - {row[2]}, ссылка на вакансию - {row[3]}"
                        )
        conn.close()
