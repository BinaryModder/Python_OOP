
class Menu_Boat:
    def __init__(self) -> None:
        self.__cur_boat = Boat()

    def start(self) -> None:
        print(
            """
Вас приветсвтует меню , предназначенное для создания корабля, выберите пункт:

РАЗДЕЛ ИНИЦИАЛИЗАЦИИ КОРАБЛЯ

1.Выбрать/Изменить имя
2.Ввести водоизмещение
3.Выбрать тип

РАЗДЕЛ ВЫВОДА ИНФОРМАЦИИО КОРАБЛЕ

4.Вывести имя корабля
5.Вывести водоизмещение корабля
6.Вывести тип корабля

7. Выйти из меню
        """)

        self.process()

    def process(self) -> None:
        user_input: int = 0

        while user_input != 7:
            user_input = int(input("Ввод: "))

            match user_input:
                case 1:
                    data = input("Введите имя корабля: ")
                    self.__cur_boat.set_name(data)
                case 2:
                    data = int(input("Введите водоизмещение корабля: "))
                    self.__cur_boat.set_displacement(data)
                case 3:
                    data = input("Введите тип корабля: ")
                    self.__cur_boat.set_type(data)

                case 4:
                    print(
                        self.__cur_boat.get_name())

                case 5:
                    print(
                        self.__cur_boat.get_displacement())

                case 6:
                    print(
                        self.__cur_boat.get_type())
                case 7:
                    pass
                case _:
                    print("Тип действия не распознан")


class Boat:
    def __init__(self, name: str = "none", displacement: int = 1,
                 type_of: str = "default") -> None:
        self.__name = name
        self.__type = type_of
        self.set_displacement(displacement)

    def set_name(self, new_name: str) -> None:
        self.__name = new_name

    def get_name(self) -> str:
        if self.__name == "none":
            print("Имя не определено")
            return ""

        return self.__name

    def set_displacement(self, new_displacement: int) -> None:
        if new_displacement <= 0:
            print("Водоизмещение должно быть больше нуля")
            return None

        self.__displacement = new_displacement

    def get_displacement(self) -> int:
        return self.__displacement

    def set_type(self, new_type: str) -> None:
        self.__type = new_type

    def get_type(self) -> str:
        if self.__type == "default":
            print("Тип корабля не определен")
            return ""

        return self.__type


def main():

    menu = Menu_Boat()
    menu.start()


if __name__ == "__main__":
    main()
