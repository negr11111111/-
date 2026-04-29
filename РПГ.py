import random 
class Hero:
    def __init__(self,name,hp,attack):
        self.name = name
        self.hp = hp 
        self.attack = attack

    def is_alive(self):
        return self.hp > 0
    
    def show_stats(self):
        print(f"Name: {self.name} | HP: {self.hp} | Attack: {self.attack}")
         
class Warrior(Hero):
    def __init__(self,name):
        super().__init__(name,hp = 120,attack = 25)

class Mage(Hero):
    def __init__(self,name):
        super().__init__(name,hp = 80,attack = 35)

class Archer(Hero):
    def __init__(self,name):
        super().__init__(name,hp = 100,attack = 20)

print("Выбери класс: Warrior / Mage / Archer")
choice = input("Класс: ").lower()

name = input("Имя Героя:")

if choice == "Warrior":
    hero = Warrior(name)
elif choice == "Mage":
    hero = Mage(name)
else:
    hero = Archer(name)

hero.show_stats()


boss_hp = 150
treasure = False
turns =  0

print("\n Ты отправляешся в подземелье:")

while hero.is_alive() and boss_hp > 0:
    print("\n Выбор действия:")
    print("1 - пойти налево(монстр)")
    print("2 - пойти направо(сундук)")
    print("3 - идти вперед(Босс)")

    action = input("Твой выбор:")

    if action == 1:
        print("\n Ты встретил монстра:") 
        monster_hp = 40

        while monster_hp > 0 and hero.is_alive():
            damage = hero.attack + random.randint(-5,5)
            monster_hp -= damage 
            print(f"Ты снес {damage}, HP монстра: {monster_hp}")

            if monster_hp > 0:
                hero.hp -= 15 
                print(" Монстр тебя атакует! HP: {hero.hp}")

    elif action == 2:
        print("\n Ты нашел сундук")
        hero.hp += 20
        hero.attack += 5
        treasure = True 
        print(" Ты усилился! HP + 20, Attack + 5")

    elif action == 3:
        print("\n Ты идешь к боссу ")
        damage = hero.attack + random.randint(0,10)
        boss_hp -= damage 
        print("Ты нанес боссу {damage} урона! HP босса: {boss_hp}")

        if boss_hp > 0:
            hero.hp -= 25
            print("Босс атакует тебя! HP: {hero.hp}")

        else:
            print("Ты стоишь на месте и теряешь время...")

        turns + 1

        if not hero.is_alive():
            print("\n Ты погиб...Игра окончена.")
            break

        if boss_hp < 0:
            print("\n Ты победил босса и прошел подземелье!")
            break

        if turns >= 10:
            print("\n Время вышло! Ты не успел победить босса ")
            break 

        print("\n == ИТОГ ==")
        hero.show_stats()

        if hero.is_alive() and boss_hp <= 0:
            if treasure:
                print("СЕКРЕТНАЯ КОНЦОВКА: ты выйграл и стал богатым!")
            else:
                print("Ты победил, но без сокровищ...") 