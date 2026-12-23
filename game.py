import random


#DEFINES
CIRCLE = 'o'
CROSS = 'x'
EMPTY = '-'

class Game:
    def __init__(self, vsAI):
        self.ended = False
        self.field = [[EMPTY] * 3 for _ in range(3)]
        self.round = 0
        self.ai = vsAI
        self.player = random.randint(0, 1)


    #Вывод поля на экран
    def _print(self) -> None:
        print('\n' * 10)

        for i in self.field:
            for j in i:
                print(j, end='')
            print('\n')


    #Функция проверки победы линией
    def _check_lines(self) -> bool:
        for i in range(3):
            first = self._get(i, 0)
            if first != EMPTY:
                if first == self._get(i, 1) and first == self._get(i, 2):
                    return True

            second = self._get(0, i)
            if second != EMPTY:
                if second == self._get(1, i) and second == self._get(2, i):
                    return True

        return False
            

    #Функция прослойка для устранения бойлер кода в _check_crosses
    def _check_cross(self, center : str, k1 : int, k2 : int) -> bool:
        return center == self._get(1 + k1, 1 + k2) and center == self._get(1 - k1, 1 - k2)


    #Функция проверки победы диагональю
    def _check_crosses(self) -> bool:
        center = self._get(1, 1)
        if center != EMPTY:
            return self._check_cross(center, 1, 1) or self._check_cross(center, 1, -1)

        return False
        

    #Функция проверки окончания игры
    def _check_win(self) -> None:
        if self._check_lines() or self._check_crosses():
            self.ended = True
            print("Игра окончена, победитель: " + self._nowside())
            return

        if self.round >= 8:
            self.ended = True
            print("Игра окончена, все клетки заняты")


    #Функция получения текущего ходящего
    def _nowside(self) -> str:
        return (self.round % 2 == 0 and CROSS or CIRCLE)


    #Проверка координаты на корректность
    def _inside(self, index : int) -> bool:
        return index >= 0 and index < 3 


    #Функция получения значения координаты
    def _get(self, x : int, y : int):
        return self.field[y][x]


    #Функция установки значения на координату
    def _set(self, x : int, y : int, val : str):
        self.field[y][x] = val


    #Функция установки 
    def _try_to_set(self, x : int, y : int) -> bool:
        if not self._inside(x) or not self._inside(y):
            print("Выходите за предел игрового поля (0-2,0-2)")
            return False

        if self._get(x, y) != EMPTY:
            print("Клетка уже занята")
            return False

        self._set(x, y, (self.round % 2 == 0 and CROSS or CIRCLE))

        return True


    #Функция обработки пользовательского ввода
    def _input(self, text : str) -> bool:
        try:
            values = [int(i) for i in text.split(',')]

        except Exception:
            print("Неверный формат ввода")
            return False

        if len(values) != 2:
            print("Неверный формат ввода")
            return False

        if self._try_to_set(*values):
            self._check_win()
            self.round += 1
            return True

        return False


    #Функция обработки хода
    def _next_step(self) -> None:
        self._print()
        res = self._input(input("Новый ход, формат ввода x,y\n"))
        while not res:
            res = self._input(input())


    #Функция шага ИИ
    def _ai_step(self) -> None:
        x, y = random.randint(0, 2), random.randint(0, 2)
        while self._get(x, y) != EMPTY:
            x, y = random.randint(0, 2), random.randint(0, 2)

        self._set(x, y, self._nowside())
        self._check_win()
        self.round += 1



    #Функция запуска цикла игры
    def _start(self):
        while not self.ended:
            if self.round % 2 == self.player or not self.ai:
                self._next_step()

            else:
                self._ai_step()
            


#Булиан в конструкторе - выбор играть против товарища, либо против простенького рандомного ИИ противника. Если выбран ИИ, 'x', 'o' распределяется рандомно 
instance = Game(True)
instance._start()