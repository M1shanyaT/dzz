# Задание 1
# Напишите функцию, которая возвращает название валюты (поле ‘Name’) с максимальным значением курса 
# с помощью сервиса www.cbr-xml-daily.ru...ly_json.js
import requests

def find_max_currency():
    response = requests.get('https://www.cbr-xml-daily.ru/daily_json.js')
    data = response.json()['Valute']
    
    max_value = 0
    max_currency_name = ""
    
    for currency in data.values():
        current_value = currency['Value'] 
        
        if current_value > max_value:
            max_value = current_value
            max_currency_name = currency['Name']
    
    return max_currency_name

print(find_max_currency())

# Задание 2
# Добавьте в класс Rate параметр diff (со значениями True или False), который в случае значения True 
# в методах курсов валют (eur, usd итд) будет возвращать не курс валюты, а изменение по сравнению 
# в прошлым значением. Считайте, self.diff будет принимать значение True только при возврате значения курса. 
# При отображении всей информации о валюте он не используется.

class Rate:
    def __init__(self, format_='value', diff=False):
        self.format = format_
        self.diff = diff  
    
    def exchange_rates(self):
        """
        Возвращает ответ сервиса с информацией о валютах в виде:
        
        {
            'AMD': {
                'CharCode': 'AMD',
                'ID': 'R01060',
                'Name': 'Армянских драмов',
                'Nominal': 100,
                'NumCode': '051',
                'Previous': 14.103,
                'Value': 14.0879
                },
            ...
        }
        """
        self.r = requests.get('https://www.cbr-xml-daily.ru/daily_json.js')
        return self.r.json()['Valute']
    
    def make_format(self, currency):
        """
        Возвращает информацию о валюте currency в двух вариантах:
        - полная информация о валюте при self.format = 'full':
        Rate('full').make_format('EUR')
        {
            'CharCode': 'EUR',
            'ID': 'R01239',
            'Name': 'Евро',
            'Nominal': 1,
            'NumCode': '978',
            'Previous': 79.6765,
            'Value': 79.4966
        }
        
        - только курс при self.format = 'value':
        Rate('value').make_format('EUR')
        79.4966
        
        - при self.diff = True возвращает изменение курса (Value - Previous):
        Rate('value', diff=True).make_format('EUR')
        -0.1799
        """
        response = self.exchange_rates()
        
        if currency in response:
            if self.format == 'full':
                return response[currency]
            
            if self.format == 'value':
                # Если включён режим diff, возвращаем изменение
                if self.diff:
                    current = response[currency]['Value']
                    previous = response[currency]['Previous']
                    return round(current - previous, 4)  # Округляем до 4 знаков
                else:
                    return response[currency]['Value']
        
        return 'Error'
    
    def eur(self):
        """Возвращает курс евро на сегодня в формате self.format"""
        return self.make_format('EUR')
        
    def usd(self):
        """Возвращает курс доллара на сегодня в формате self.format"""
        return self.make_format('USD')
    
    def brl(self):
        """Возвращает курс бразильского реала на сегодня в формате self.format"""
        return self.make_format('BRL')

# Задание 3
# Напишите класс Designer, который учитывает количество международных премий. Подсказки в коде занятия 
# (“Ноутбук к лекциям «Понятие класса» + презентация”, zip-файл “Используемый ноутбук к лекциям «Понятие класса»).

class Employee:
    def __init__(self, name, seniority):
        self.name = name
        self.seniority = seniority
        self.grade = 1
    
    def grade_up(self):
        """Повышает уровень сотрудника"""
        self.grade += 1
    
    def publish_grade(self):
        """Публикация результатов аккредитации сотрудников"""
        print(self.name, self.grade)
    
    def check_if_it_is_time_for_upgrade(self):
        pass


class Developer(Employee):
    def __init__(self, name, seniority):
        super().__init__(name, seniority)
    
    def check_if_it_is_time_for_upgrade(self):
        self.seniority += 1
        
        if self.seniority % 5 == 0:
            self.grade_up()
        
        return self.publish_grade()


class Designer(Employee):
    def __init__(self, name, seniority, awards=2):
        """
        Конструктор класса Designer.
        awards - количество международных премий (по умолчанию 2, так как при выходе на работу уже есть 2 премии)
        """
        super().__init__(name, seniority)
        self.awards = awards
        self.bonus_points = awards * 2  # каждая премия даёт +2 балла
    
    def add_award(self):
        """Добавляет международную премию (+2 балла)"""
        self.awards += 1
        self.bonus_points += 2
        print(f"{self.name} получил международную премию! +2 балла. Всего премий: {self.awards}")
    
    def check_if_it_is_time_for_upgrade(self):
        """
        Проверяет, нужно ли повысить уровень сотрудника.
        Для дизайнеров: повышение на 1 грейд за каждые 7 баллов.
        Баллы = стаж (seniority) + бонусы за премии (bonus_points).
        """
        # Увеличиваем стаж на 1 (каждая аккредитация)
        self.seniority += 1
        
        # Считаем общее количество баллов:
        # стаж + бонусы от премий (каждая премия даёт +2 балла)
        total_points = self.seniority + self.bonus_points
        
        # Проверяем, сколько раз можно повысить грейд
        # Повышение за каждые 7 баллов
        new_grade = 1 + (total_points // 7)
        
        # Повышаем грейд до нужного уровня
        while self.grade < new_grade:
            self.grade_up()
        
        # Публикуем результаты
        return self.publish_grade()



