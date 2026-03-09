from abc import ABC, abstractmethod
from typing import Any, Union

import requests

from src.utils import get_logging

logger_api = get_logging(__file__)


class BaseHeadHunterAPI(ABC):
    """
    Абстрактный родительский класс для подключения по API
    """

    @abstractmethod
    def __connect_api(self):
        pass

    @abstractmethod
    def get_vacancies(self):
        pass

    @abstractmethod
    def get_employers(self):
        pass


class HeadHunterAPI(BaseHeadHunterAPI, ABC):
    """
    Класс для работы с API HeadHunter
    Класс BaseHeadHunterAPI является родительским классом
    """

    def __init__(self, employers_id: list):
        logger_api.info("Инициализация данных для подключения")
        self.__url = "https://api.hh.ru/vacancies"
        self.__headers = {"User-Agent": "HH-User-Agent"}
        self.__params = {"text": "", "page": 0, "per_page": 100}
        self.__vacancies = []
        self.__employers_id = employers_id

    def _BaseHeadHunterAPI__connect_api(self):
        """
        Функция для получения вакансий по заданному слову.
        Приводит полученный список к нужному виду.
        """
        logger_api.info("Запуск функция connect_api")
        while self.__params.get("page") != 2:
            try:
                logger_api.info("Отправка GET-запроса")
                response = requests.get(self.__url, headers=self.__headers, params=self.__params)
            except Exception as e:
                logger_api.error(f"Произошла ошибка при выполнении GET-запроса: {e}")
                print(f"Произошла ошибка {e}")
                return False
            else:
                status_code = response.status_code

                if status_code == 200:
                    logger_api.info(f"Данные получены: {status_code}")
                    vacancies = response.json()["items"]
                    self.__vacancies.extend(vacancies)
                    self.__params["page"] += 1
                    return True
                else:
                    logger_api.error(f"Ошибка при получении данных: {status_code}")
                    print("Error:", status_code, response.text)
                    return False
        return False

    def get_vacancies(self) -> Union[str, list[Any]]:
        """Получает список вакансий
        по
        заданным
        организациям
        """

        if not self._BaseHeadHunterAPI__connect_api():
            return "Ошибка при подключении к сервису"
        page = 0
        result = []

        url = "https://api.hh.ru/vacancies"

        while page < 20:

            params = {"employer_id": self.__employers_id, "per_page": 100, "page": page}

            response = requests.get(url, params=params)
            vacancies = response.json()

            if vacancies.get("items"):
                for vacancy in vacancies.get("items"):
                    if vacancy.get("salary") is None or vacancy.get("salary").get("from") is None:
                        salary = 0
                    else:
                        salary = vacancy["salary"]["from"]

                    result.append(
                        [
                            vacancy["id"],
                            vacancy["name"],
                            vacancy["employer"]["name"],
                            salary,
                            vacancy["alternate_url"],
                        ]
                    )
            else:
                page += 1
                continue
            page += 1

        if not result:
            return "Подходящих вакансий не найдено"

        return result

    def get_employers(self):
        """Получает информацию о выбранных организациях"""

        if not self._BaseHeadHunterAPI__connect_api():
            return "Ошибка при подключении к сервису"

        result = []

        for id_number in self.__employers_id:
            url = f"https://api.hh.ru/employers/{id_number}"

            response = requests.get(url)
            employer = response.json()

            if employer:
                next_employer = [
                    employer.get("id"),
                    employer.get("name"),
                    employer.get("open_vacancies"),
                ]

                result.append(next_employer)

        return result


# if __name__ == "__main__":
#     hh = HeadHunterAPI()
#     hh_vacancies = hh.get_vacancies("Python")
#     print(hh_vacancies)
