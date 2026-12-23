# №1
def var1():
    try:
        f = open("дано1.txt", "r", encoding="utf-8")
        sp = f.readlines()
        f.close()
        if not sp:
            print("Файл пустой")
            return
        n = int(sp[0].strip())
        if n < 1 or len(sp) - 1 < n:
            print("В файле не хватает строк")
            return
        bs = float("inf")
        ost = [0, bs, bs]
        for i in sp[1:n + 1]:
            kus = i.split()
            if len(kus) != 2:
                print("В строке должно быть два числа")
                return
            a, b = map(int, kus)
            if a <= 0 or b <= 0:
                print("Числа должны быть положительными")
                return
            nov = [bs, bs, bs]
            for q in range(3):
                nov[(q + a) % 3] = min(nov[(q + a) % 3], ost[q] + a)
                nov[(q + b) % 3] = min(nov[(q + b) % 3], ost[q] + b)
            ost = nov
        rez = min(ost[1], ost[2])
        if rez == bs:
            print("Нельзя получить сумму, не кратную 3")
        else:
            print(rez)
    except IndexError:
        print("В файле не хватает строк")
    except ValueError:
        print("Неправильный тип данных")
    except FileNotFoundError:
        print("Файл не найден")
    except OSError:
        print("Не удалось открыть файл")
    except Exception as e:
        print("Сбой:", e)

# №2
def var2():
    try:
        with open("дано2.txt", encoding="utf-8") as f:
            st = f.readline()
            if not st.strip():
                print("Файл пустой")
                return
            n = int(st.strip())
            if n < 1:
                print("Неверное количество учеников")
                return
            ch = {}
            for i in range(n):
                st = f.readline()
                if not st:
                    print("В файле не хватает строк")
                    return
                kus = st.split()
                if len(kus) != 2:
                    print("Нужны фамилия и имя через пробел")
                    return
                fam = kus[0]
                ch[fam] = ch.get(fam, 0) + 1
                if ch[fam] == 1:
                    print(fam)
                else:
                    print(f"{fam}{ch[fam]}")
    except ValueError:
        print("Неправильный тип данных")
    except IndexError:
        print("В файле не хватает строк")
    except OSError:
        print("Не удалось открыть файл")
    except FileNotFoundError:
        print("Файл не найден")
    except Exception as e:
        print("Сбой:", e)

# №4
def var4():
    try:
        f = open("дано4.txt", "r", encoding="utf-8")
        sp = f.readlines()
        f.close()
        if not sp:
            print("Файл пустой")
            return
        n = int(sp[0].strip())
        if n < 1 or len(sp) - 1 < n:
            print("В файле не хватает строк")
            return
        sl = {}
        for i in sp[1:n + 1]:
            fl = i.strip()
            if not fl:
                print("Пустая строка вместо фильма")
                return
            if fl in sl:
                sl[fl] += 1
            else:
                sl[fl] = 1
        rez = sorted(sl.items(), key=lambda x: x[1], reverse=True)
        for i, q in rez:
            print(i, q)
    except ValueError:
        print("Неправильные данные в файле")
    except IndexError:
        print("В файле не хватает строк")
    except FileNotFoundError:
        print("Такого файла нет")
    except OSError:
        print("Не удалось открыть файл")
    except Exception as e:
        print("Сбой:", e)

# №7
def var7():
    try:
        f = open("дано7.txt", "r", encoding="utf-8")
        sp = f.readlines()
        f.close()
        if not sp:
            print("Файл пустой")
            return
        n = int(sp[0].strip())
        if n < 1 or len(sp) - 1 < n:
            print("В файле не хватает строк")
            return
        sl = {}
        for i in sp[1:n + 1]:
            kus = i.split()
            if len(kus) != 3:
                print("В строке нужны телефон, фамилия и тариф")
                return
            tel, fam, tar = kus
            sl[tar] = sl.get(tar, 0) + 1
        if not sl:
            print("Пусто")
        else:
            pop = max(sl, key=sl.get)
            print(pop, sl[pop])
    except IndexError:
        print("В файле не хватает строк")
    except ValueError:
        print("Неправильный тип данных")
    except FileNotFoundError:
        print("Файл не найден")
    except OSError:
        print("Не удалось открыть файл")
    except Exception as e:
        print("Сбой:", e)
def glav():
    while True:
        print("\nМеню")
        print("1. Минимальная сумма")
        print("2. Логины учеников")
        print("4. Голосование за фильмы")
        print("7. Популярный тариф")
        print("0. Выход")
        vyb = input("Введите пункт: ")
        if vyb == "0":
            print("Готово")
            break
        vr = {"1": var1, "2": var2, "4": var4, "7": var7}
        if vyb in vr:
            try:
                vr[vyb]()
            except IndexError:
                print("В файле не хватает строк")
            except ValueError:
                print("Неправильный тип данных")
            except FileNotFoundError:
                print("Файл не найден")
            except OSError:
                print("Не удалось открыть файл")
            except Exception as e:
                print(e)
        else:
            print("Нет такого пункта, введите ещё раз")
if __name__ == "__main__":
    glav()
