import requests
import time
urlv = input("ваш город").lower()
lict = []
lict.append(urlv)
lang = input("Ваш язык - ru, en и тд ").lower()
f = 100
while True:
    url = requests.get(f"http://wttr.in/{urlv}?format=3&lang={lang}")
    a = int(input("1.Избранные города 2. Посмотреть погоду 3.Текущий город 4.Назад 5.Стоп 6.Сменить город 7.Добавить в избранные 8.Импорт "))
    if a == 3:
        print(urlv)
    elif a == 2:
        if url.status_code == 200:
            print("Ошибок нет")
            print(url.text)
        else:
            print("Ошибка! Жду 1 минуту")
            time.sleep(60)
            print("Пробуем снова...")
            if url.status_code == 200:
                 print(url.text)
            else:
                print("Ошибка! Возвращаю назад...")
                print(a)
    elif a == 1:
            print(lict)
    elif a == 4:
            print(a)
    elif a == 6:
         ac = input("Введите город").lower()
         urlv = ac
         print("Город сменен!")
    elif a == 7:
         asd = input("Введите город...").lower()
         lict.append(asd)
         print("Успешно!")
    elif a == 8:
         print("Выберите значение, где 1 город = 0, второй = 1 и т.д. Лист:  ", lict )
         jk =  int(input("ввод.."))
         if 0 <= jk < len(lict):
              adfg = lict[jk]
              print("Выбор: " + adfg)
              urlv = adfg
              print("Успешно!")
              print(a)
         else:
              ff = int(input("Не правильно! попробуй снова. 1.Назад 2.Еще раз"))
              if ff == 1:
                   print(a)
              elif ff == 2:
                    jks =  int(input("ввод.."))
                    if 0 <= jks < len(lict):
                        adfg = lict[jks]
                        print("Выбор: " + adfg)
                        urlv = adfg
                        print("Успешно!")
                        print(a)
                    else:
                         print(a)
              else:
                   print("Не понял...")
                   print(a)
    elif a == 5:
          break
    else: 
         print("Не понимаю команды.")
        
