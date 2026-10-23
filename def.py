import sys

health = 100
health_evil = 100
password = "123456"
inventory = []


def show_health_evil(hp_ev):
    print("Здоровье врага:", hp_ev)


def show_health(hp):
    print("Здоровье:", hp)


def death(hp):
    show_health(hp)
    print("Вы погибли, игра окончена.")
    sys.exit()


def attack(hp_ev, damage):
    return max(0, hp_ev - damage)


def death_evil(hp_ev):
    if hp_ev <= 0:
        print("Вы убили тролля и выиграли!")
        sys.exit()


def damage_pl(hp, damage):
    return max(0, hp - damage)

def look_inv():
    inv = " ".join(inventory)
    print(inv)

def sword_damage():
    if "меч" in inventory:
        return 20
    else:
        return 5

def heal(hp):
    if "зелье" in inventory:
        inventory.remove("зелье")
        hp = min(100, hp + 30)
        print("Вы выпили зелье. Здоровье: ", hp)
    else:
        print("У вас нет зелья.")
        return hp

def check_password():
    entered_password = input("Введите пароль: ")

    if entered_password == password:
        return True
    else:
        return False

print("Вы вошли в замок.")
print("Вы оглянулись.")
print("Справа — темный коридор, впереди — большая лестница, слева — дверь.")

while True:
    startCh = input("Куда пойти? 1) налево 2) направо 3) вперед: ").strip()

    if startCh == "1":
        print("Вы подергали за ручку. Дверь закрыта.")
        print("На полу лежит меч. 1 - подобрать, 2 - уйти ")
        sword = int(input())
        if sword == 1:
            if "меч" not in inventory:
                inventory.append("меч")
            else:
                print("У вас уже есть меч.")

            look_inv()

        elif sword == 2:
            break

    elif startCh == "2":
        print("Вы вошли в темноту. Там были летучие мыши с острыми, как лезвия, крыльями. Улетев, они порезали вас. -10 хп")
        health = damage_pl(health, 10)
        show_health(health)

        if health <= 0:
            death(health)
        print("Вы нашли бумажку с надписью: 'Пароль: 123456'")

    elif startCh == "3":
        break
    
    else:
        print("Введите 1, 2 или 3.")

print("Поднявшись по лестнице, вы увидели свое отражение. Вы попали в зеркальный лабиринт. Дверь захлопнулась. Вы можете пойти во все стороны.")

while True:
    stairs = input("Куда? 1) налево 2) направо 3) вперед: ").strip()

    if stairs == "1":
        print("Вы врезались в стекло.")

    elif stairs == "2":
        print("Вы прошли и наткнулись на тролля.")
        show_health_evil(health_evil)
        break
    
    elif stairs == "3":
        print("Вы прошли вперед и нашли дверь с кодовым замком.")

        while True:
            if check_password():
                print("Пароль подходит. Дверь открылась.")
                print("За дверью оказался выход из замка. Вы победили!")
                sys.exit()
            else:
                print("пароль неверный.")

    else:
        print("Введите 1, 2 или 3.")

while True:
    fight_start = input("1 — Убежать, 2 — Ударить: ").strip()

    if fight_start == "1":
        print("Тролль догнал вас и убил ударом по голове.")
        health = damage_pl(health, health)
        death(health)

    elif fight_start == "2":
        damage = sword_damage()
        health_evil = attack(health_evil, damage)
        print("Вы ударили тролля и нанесли ему", damage, "урона.")
        show_health_evil(health_evil)
        death_evil(health_evil)
        break
    
    else:
        print("Введите 1 или 2.")

while True:
    fight = input("1 — Продолжить бой, 2 — Убежать: ").strip()

    if fight == "1":
        damage = sword_damage()
        health_evil = attack(health_evil, damage)
        print("Вы ударили тролля и нанесли ему", damage, "урона.")
        show_health_evil(health_evil)
        death_evil(health_evil)

    elif fight == "2":
        print("Тролль догнал вас и убил ударом по голове.")
        health = damage_pl(health, health)
        death(health)

    else:
        print("Введите 1 или 2.")
               

         

