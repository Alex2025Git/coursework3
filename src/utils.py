import logging
import os


def get_current_dir_file(name_dir: str, name_file: str, path: str) -> str:
    current_dir = os.path.dirname(path)
    file_log = os.path.join(current_dir, "..", name_dir, name_file)

    return file_log


def get_logging(modul_path: str) -> logging.Logger:
    name_file = modul_path[modul_path.find("src") + 4 : modul_path.find(".py")]
    # Создаем логгер
    logger = logging.getLogger(name_file + ".py")
    # Задаем уровень
    logger.setLevel(logging.INFO)
    # Создаем хендлер для вывода в файл
    file_handler = logging.FileHandler(get_current_dir_file("logs", name_file + ".log", modul_path), "w", "utf-8")
    # Создаем формататер
    file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s: %(message)s")
    # Устанавлеваем форматер
    file_handler.setFormatter(file_formatter)
    # Устанавлеваем форматер добавляем хендлер
    logger.addHandler(file_handler)

    return logger
