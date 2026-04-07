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
# C_ost = 50000
# Am_lst = []
# C_ost_lst = []
# for i in range(9):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 50000, T: 9, L: 0})
#     Am_lst.append(round(Am.subs({C: 50000, T: 9, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)

# # 2 способ
# Aj = 0
# C_ost = 50000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(9):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 50000, T: 9, k: 2})

#     Am_lst_2.append(round(Am.subs({C: 50000, T: 9, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)
# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 10)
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
# labels = [str(x) for x in range(1, 10)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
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
# labels = [str(x) for x in range(1, 10)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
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
# my_little_secret = os.environ['MY_LITTLE_SECRET']
# print(my_little_secret)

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

#     Am_lst_2.append(round(Am.subs({C: 1000000, T: 15, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)
# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 16)
# table1 = list(zip(Y, C_ost_lst, Am_lst)) #"Что это означает?"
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
# labels = [str(x) for x in range(1, 16)] #"Что это означает?"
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
# tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"]) #"Что это означает?""
# tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
# plt.bar(tfame["Y"], tfame["Am_lst"])
# plt.savefig("chart11.png")
# plt.figure()
# plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
# plt.savefig("chart12.png")
# plt.figure()
# #Все правильно, проверила Малахова Д.С., 5/5

#ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ
# 1 ЭТАП: созданы секреты SECRET_KEY_ML и API_TOKEN
# 2 ЭТАП: написание кода контейнера
import pandas as pd
import matplotlib.pyplot as plt
import base64
import os

# Имитация проверки входящих данных на вредоносный код
def validate_data(data):
    forbidden_chars = ["DROP", "DELETE", "exec("]
    return not any(char in data for char in forbidden_chars)

# Функция шифрования данных 
def encrypt_data(data):
    key = os.getenv('SECRET_KEY_ML')
    combined = f"{data}:{key}"
    return base64.b64encode(combined.encode()).decode()

# Основной блок расчета и логики защиты
def process_container():
    # Исходные данные
    raw_inputs = ["User_Query_01", "Model_Update_Node", "Malicious_DROP_Table"]
    results = []

    for item in raw_inputs:
        is_safe = validate_data(item)
        status = "Безопасно" if is_safe else "Заблокировано"
        encrypted = encrypt_data(item) if is_safe else "Не зашифровано"
        results.append({"Input": item, "Status": status, "Encrypted_Payload": encrypted})

    # Создание таблицы результатов
    df = pd.DataFrame(results)
    print(df)

    #Контейнер визуализации
    plt.figure(figsize=(6, 4))
    df['Status'].value_counts().plot(kind='bar', color=['green', 'red'])
    plt.savefig('results.png')

if __name__ == "__main__":
    process_container()