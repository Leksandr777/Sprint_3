import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def get_name_items(self):
        return self.__name_items
    
    @property
    def get_number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')

            if name not in self.__item_price:
                raise NameError('Позиция отсутствует в товарном справочнике')

            self.__name_items.append(name)
            self.__number_items += 1
            print(f"Товар '{name}' успешно добавлен в чек")
            return True

        except ValueError as e:
            print(f"Ошибка: {e}")
            return False

        except NameError as e:
            print(f"Ошибка: {e}")
            return False

        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")
            return False

    def delete_item_from_check(self, name):
        try:

            if name not in self.__name_items:
                raise NameError('Позиция отсутствует в чеке')

            self.__name_items.remove(name)
            self.__number_items -= 1
            print(f"Товар '{name}' успешно добавлен в чек")
            return True  
        
        except NameError as e:
            print(f"Ошибка: {e}")
            return False
        
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")
            return False
        
    def check_amount(self):

        if not self.__name_items:
            return 0.0
        
        total=[]
        total_sum = 0.0

        for i in self.__name_items:
            total.append(self.__item_price[i])

        for i in total:
            total_sum+=i
        
        if self.__number_items > 10:
            total_sum=total_sum-(total_sum*0.1)

        return total_sum
        
    def twenty_percent_tax_calculation(self):

        if not self.__name_items:  
          return 0.0
       
        twenty_percent_tax = []
        total = []
        total_sum=0.0

        for item in self.__name_items:
            if item in self.__tax_rate and self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])

        for i in total:
            total_sum+=i

        if self.__number_items > 10:
            total_sum =total_sum-(total_sum*0.1)

        twenty_vat_total = (total_sum * 0.2)

        return twenty_vat_total       

    def ten_percent_tax_calculation(self):

        if not self.__name_items:  
            return 0.0

        ten_percent_tax = []
        total = []
        total_sum=0.0

        for item in self.__name_items:
            if item in self.__tax_rate and self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])

        for i in total:
            total_sum+=i

        if self.__number_items > 10:
            total_sum =total_sum-total_sum*0.1

        ten_vat_total = total_sum * 0.1

        return ten_vat_total         

    def total_tax(self):
        ten_vat_total = self.ten_percent_tax_calculation()
        twenty_vat_total = self.twenty_percent_tax_calculation()
        total_vat = ten_vat_total + twenty_vat_total
        return total_vat

    @staticmethod
    def get_telephone_number(telephone_number):

        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')

        telephone_str = str(telephone_number)

        if len(telephone_str) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        full_number = f"+7{telephone_str}"

        return full_number

#примеры использования

# Создаём экземпляр класса
cash_register = OnlineSalesRegisterCollector()

# добавляем товар
print("\n Добавление товара:")
cash_register.add_item_to_cheque('чипсы')

# получаем список товаров
print("\n Список товаров в чеке:")
print(cash_register.get_name_items)

# получаем количество товаров
print("\n Количество товаров в чеке:")
print(cash_register.get_number_items)

# удаляем товар
print("\n Удаление товара:")
cash_register.delete_item_from_check('чипсы')

# Добавление товаров
print("\n Добавление товаров:")
cash_register.add_item_to_cheque('чипсы')
cash_register.add_item_to_cheque('кола')
cash_register.add_item_to_cheque('молоко')
cash_register.add_item_to_cheque('кефир')

# считаем общую сумму
print("\n Общая сумма чека:")
print(f"{cash_register.check_amount()} руб.")

# считаем  НДС 20 %
print("\n НДС для товаров со ставкой 20 %:")
print(f"{cash_register.twenty_percent_tax_calculation()} руб.")

# считаем  НДС 10 %
print("\n НДС для товаров со ставкой 10 %:")
print(f"{cash_register.ten_percent_tax_calculation()} руб.")

#  общая сумма НДС
print("\n Общая сумма НДС по чеку:")
print(f"{cash_register.total_tax()} руб.")

#  получаем номер телефона
print("\n Номер телефона покупателя:")
try:
    phone = OnlineSalesRegisterCollector.get_telephone_number(9123456789)
    print(phone)
except ValueError as e:
    print(f"Ошибка: {e}")