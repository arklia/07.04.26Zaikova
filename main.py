# from sympy import *
# k, T, C, L = symbols("k C T L")
# # Общее задание, пункт 1
# C_ost = 100000
# Am_lst = []
# C_ost_lst = []
# for i in range(5):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 100000, T: 5, L: 0})
#     Am_lst.append(round(Am.subs({C: 100000, T: 5, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)
# # Общее задание, пункт 2
# Aj = 0
# C_ost = 100000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(5):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 100000, T: 5, k: 2})

#     Am_lst_2.append(round(Am.subs({C: 100000, T: 5, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)

# # Общее задание, пункт 3
# # 1 способ
# from sympy import *
# k, T, C, L = symbols("k C T L")
# C_ost = 30000
# Am_lst = []
# C_ost_lst = []
# for i in range(8):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 30000, T: 8, L: 0})
#     Am_lst.append(round(Am.subs({C: 30000, T: 8, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)
# # 2 способ
# Aj = 0
# C_ost = 30000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(8):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 30000, T: 8, k: 2})
#     Am_lst_2.append(round(Am.subs({C: 30000, T: 8, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)

# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 9)
# table1 = list(zip(Y, C_ost_lst, Am_lst))
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
# print(tfame)
# print(tfame2)

# # Контейнер визуализатора
# import numpy as np
# import matplotlib.pyplot as plt
# plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
# plt.savefig("chart1.png")
# plt.figure()
# plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
# plt.savefig("chart2.png")
# plt.figure()


# vals = Am_lst
# labels = [str(x) for x in range(1, 9)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,
#     labels=labels,
#     shadow=True,
#     wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart3.png")
# plt.figure()

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 9)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,
#     labels=labels,
#     shadow=True,
#     wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart4.png")
# plt.figure()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
# plt.bar(tfame["Y"], tfame["Am_lst"])
# plt.savefig("chart5.png")
# plt.figure()
# plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
# plt.savefig("chart6.png")
# plt.figure()

# # ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ
# # Вариант 2
# # 1 способ
# from sympy import *

# k, T, C, L = symbols("k C T L")
# C_ost = 1000000
# Am_lst = []
# C_ost_lst = []
# for i in range(15):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 1000000, T: 15, L: 0})
#     Am_lst.append(round(Am.subs({C: 1000000, T: 15, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)

# # 2 способ
# Aj = 0
# C_ost = 1000000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(9):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 1000000, T: 15, k: 2})

#     Am_lst_2.append(round(Am.subs({C: 1000000, T: 15, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)
# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 16)
# table1 = list(zip(Y, C_ost_lst, Am_lst))
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
# print(tfame)
# print(tfame2)

# # Контейнер визуализатора
# import numpy as np
# import matplotlib.pyplot as plt

# plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
# plt.savefig("chart7.png")
# plt.figure()
# plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
# plt.savefig("chart8.png")
# plt.figure()

# vals = Am_lst
# labels = [str(x) for x in range(1, 16)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,
#     labels=labels,
#     shadow=True,
#     wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart9.png")
# plt.figure()

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 16)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,labels=labels,shadow=True, wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart10.png")
# plt.figure()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
# plt.bar(tfame["Y"], tfame["Am_lst"])
# plt.savefig("chart11.png")
# plt.figure()
# plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
# plt.savefig("chart12.png")
# plt.figure()

#ЛАБОРАТОРНАЯ РАБОТА №3
#1 задание делала с Икрамовым
# import os
# Sec_Zaikova_1 = os.environ[SEC_ZAIKOVA_1]
# print(SEC_ZAIKOVA_1)
# Sec_Zaikova_2 = os.environ[SEC_ZAIKOVA_2]
# print(SEC_ZAIKOVA_2)
# Sec_Zaikova_3 = os.environ[SEC_ZAIKOVA_3]
# print(SEC_ZAIKOVA_3)

#2 задание
# 1 вариант
# 1 способ
# from sympy import *

# k, T, C, L = symbols("k C T L")
# C_ost = 1000000
# Am_lst = []
# C_ost_lst = []
# for i in range(15):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 1000000, T: 15, L: 0})
#     Am_lst.append(round(Am.subs({C: 1000000, T: 15, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)

# # 2 способ
# Aj = 0
# C_ost = 1000000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(15):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 1000000, T: 15, k: 2})
#     Am_lst_2.append(round(Am.subs({C: 1000000, T: 15, k: 2}), 2))  #Что это означает? - это добавление в список Am_lst_2 округленного значения выражения Am.subs({C: 1000000, T: 15, k: 2}) с двумя знаками после запятой. 
#Согласен, 5/5 - Икрамов Г.А.
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)
# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 16)
# table1 = list(zip(Y, C_ost_lst, Am_lst)) 
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
# print(tfame)
# print(tfame2)

# # Контейнер визуализатора
# import numpy as np
# import matplotlib.pyplot as plt

# plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am") 
# plt.savefig("chart7.png")
# plt.figure()
# plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
# plt.savefig("chart8.png")
# plt.figure()

# vals = Am_lst
# labels = [str(x) for x in range(1, 16)] #Что это означает? - это создание списка строковых представлений чисел от 1 до 15.(Икрамов Г.А.)
#Согласен, 5/5 - Икрамов Г.А.
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,
#     labels=labels,
#     shadow=True,
#     wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart9.png")
# plt.figure()

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 16)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)  #Что это означает? - это создание кортежа, который определяет, насколько каждый сектор будет выдвинут от центра круговой диаграммы. (Икрамов Г.А.)
#Согласен, 5/5 - Икрамов Г.А.
# fig, ax = plt.subplots()
# ax.pie(
#     vals,labels=labels,shadow=True, wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart10.png")
# plt.figure()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
# plt.bar(tfame["Y"], tfame["Am_lst"])
# plt.savefig("chart11.png")
# plt.figure()
# plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
# plt.savefig("chart12.png")
# plt.figure()
# #Все правильно, проверила Малахова Д.С., 5/5

# #ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ
# # 1 ЭТАП: созданы секреты SECRET_KEY_ML и API_TOKEN
# # 2 ЭТАП: написание кода контейнера
import pandas as pd
import matplotlib.pyplot as plt
import base64
import os

#Функция проверки входящих данных на вредоносный код
def validate_data(data):
    forbidden_chars = ["DROP", "DELETE", "exec(", "script", "alert(", "<script>", "def", "import", "eval("]
    return not any(char in data for char in forbidden_chars) 

#Функция шифрования данных 
def encrypt_data(data):
    key = os.getenv('SECRET_KEY_ML') 
    combined = f"{data}:{key}" 
    return base64.b64encode(combined.encode()).decode()

#Основной блок расчета и логики защиты
def process_container():
    #Ввод данных
    raw_inputs = ["Zaikova KP-23-11", "Korneev", "DROP TABLE", "test_exec(", "alert(123)", "lol", "Тестовый ввод данных", "12345", "another test", "def", "/*=+$/%", "--DROP TABLE"]
    results = []

    for item in raw_inputs: 
        is_safe = validate_data(item)
        status = "Безопасно" if is_safe else "Заблокировано"
        encrypted = encrypt_data(item) if is_safe else "Не зашифровано"
        results.append({"Ввод": item, "Статус": status, "Результат шифрования": encrypted})
    
    #Табличный вывод
    df = pd.DataFrame(results)
    print(df)

    #Контейнер визуализации
    #Создание первого изображения
    plt.figure(figsize=(6, 4))
    ax = df['Статус'].value_counts().plot(kind='bar', color=['green', 'red'])
    ax.set_xticklabels(ax.get_xticklabels(), rotation=90)
    plt.xlabel('Статус проверки')
    plt.ylabel('Количество запросов')
    plt.title('Статус проверки ввода данных')
    plt.tight_layout()
    plt.savefig('results.png')
    
    #Создание второго изображения
    plt.figure(figsize=(6, 4))
    stats = df['Статус'].value_counts()
    ax = stats.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['green', 'red'])
    ax.set_ylabel('')
    plt.title('Процентное соотношение результатов фильтрации')
    plt.tight_layout()
    plt.savefig('results2.png')

    #Создание третьего изображения
    plt.figure(figsize=(8, 4))
    stats = df['Статус'].value_counts()
    stats.plot(kind='barh', color=['green', 'red'])
    plt.xlabel('Количество запросов')
    plt.ylabel('Результат проверки')
    plt.title('Разрез фильтрации данных')
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('results3.png')

if __name__ == "__main__":
    process_container()