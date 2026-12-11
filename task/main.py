class Boat:
    """Корабль с названием, водоизмещением и типом."""

    def __init__(self, name: str = "Без названия", displacement: int = 1,
                 type_of: str = "Не указан") -> None:
        """Создаёт корабль с заданными характеристиками."""
        self.__name = "Без названия"
        self.__displacement = 1
        self.__type = "Не указан"

        self.set_name(name)
        self.set_displacement(displacement)
        self.set_type(type_of)

    def set_name(self, new_name: str) -> None:
        """Задаёт название корабля."""
        self.__name = new_name

    def get_name(self) -> str:
        """Возвращает название корабля."""
        return self.__name

    def set_displacement(self, new_displacement: int) -> None:
        """Задаёт положительное водоизмещение корабля."""
        if new_displacement <= 0:
            print("Водоизмещение должно быть больше нуля")
            return

        self.__displacement = new_displacement

    def get_displacement(self) -> int:
        """Возвращает водоизмещение корабля."""
        return self.__displacement

    def set_type(self, new_type: str) -> None:
        """Задаёт непустой тип корабля."""
        if not new_type:
            print("Тип корабля не должен быть пустым")
            return

        self.__type = new_type

    def get_type(self) -> str:
        """Возвращает тип корабля."""
        return self.__type

    def increase_displacement(self, amount: int) -> None:
        """Увеличивает водоизмещение на положительную величину."""
        if amount <= 0:
            print("Увеличение должно быть больше нуля")
            return

        self.set_displacement(self.__displacement + amount)

    def decrease_displacement(self, amount: int) -> None:
        """Уменьшает водоизмещение с проверкой допустимого значения."""
        if amount <= 0:
            print("Уменьшение должно быть больше нуля")
            return

        self.set_displacement(self.__displacement - amount)

    def show_info(self) -> None:
        """Выводит характеристики корабля."""
        print(f"Название: {self.get_name()}")
        print(f"Водоизмещение: {self.get_displacement()} т")
        print(f"Тип: {self.get_type()}")


class MenuBoat:
    """Меню управления кораблями."""

    def __init__(self, boats: list[Boat]) -> None:
        """Сохраняет список кораблей и выбирает первый."""
        self.__boats = boats
        self.__cur_boat = boats[0]

    def start(self) -> None:
        """Выводит приветствие и запускает меню."""
        print("Вас приветствует меню управления кораблями.")
        self.process()

    def process(self) -> None:
        """Обрабатывает команды пользователя до выхода из меню."""
        user_input = 0

        while user_input != 7:
            print(f"\nТекущий корабль: {self.__cur_boat.get_name()}")
            print("""
1. Изменить имя
2. Ввести водоизмещение (целое число тонн)
3. Изменить тип
4. Вывести имя
5. Вывести водоизмещение
6. Вывести тип
7. Выйти из меню
8. Увеличить водоизмещение
9. Уменьшить водоизмещение
10. Вывести всю информацию
11. Выбрать корабль
""")
            user_input = int(input("Ввод: "))

            match user_input:
                case 1:
                    self.__cur_boat.set_name(input("Имя корабля: "))
                case 2:
                    value = int(input("Водоизмещение, т: "))
                    self.__cur_boat.set_displacement(value)
                case 3:
                    self.__cur_boat.set_type(input("Тип корабля: "))
                case 4:
                    print(self.__cur_boat.get_name())
                case 5:
                    print(self.__cur_boat.get_displacement())
                case 6:
                    print(self.__cur_boat.get_type())
                case 7:
                    print("Работа программы завершена.")
                case 8:
                    amount = int(input("На сколько увеличить, т: "))
                    self.__cur_boat.increase_displacement(amount)
                case 9:
                    amount = int(input("На сколько уменьшить, т: "))
                    self.__cur_boat.decrease_displacement(amount)
                case 10:
                    self.__cur_boat.show_info()
                case 11:
                    for i in range(len(self.__boats)):
                        print(f"{i}. {self.__boats[i].get_name()}")

                    number = int(input("Номер корабля: "))

                    if not 0 <= number < len(self.__boats):
                        print("Корабля с таким номером нет")
                    else:
                        self.__cur_boat = self.__boats[number]
                case _:
                    print("Тип действия не распознан")


class Main:
    """Запуск демонстрации и меню управления кораблями."""

    @staticmethod
    def main() -> None:
        """Создаёт корабли, демонстрирует методы и запускает меню."""
        first_boat = Boat()
        second_boat = Boat("Аврора", 6731, "Крейсер")

        print("Корабль, созданный без параметров:")
        first_boat.show_info()

        print("\nКорабль, созданный с параметрами:")
        second_boat.show_info()

        print("\nДемонстрация изменения полей и дополнительных методов:")
        first_boat.set_name("Мир")
        first_boat.set_type("Парусник")
        first_boat.set_displacement(2247)
        first_boat.increase_displacement(100)
        print(f"После увеличения: {first_boat.get_displacement()} т")
        first_boat.decrease_displacement(100)
        first_boat.show_info()

        menu = MenuBoat([first_boat, second_boat])
        menu.start()


if __name__ == "__main__":
    Main.main()
