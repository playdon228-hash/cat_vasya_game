from unit import Character, Monster
from spell import Fireball, IceLance, LightningBolt

# Создаем персонажей
warrior = Character(18, 12, 16, 8, 10, 10, "warrior")
mage = Character(6, 10, 8, 18, 20, 12, "mage")
hunter = Character(12, 20, 14, 12, 10, 8, "hunter")

print("Наши герои:")
print(warrior)
print(mage)
print(hunter)
print()

# Создаем заклинания
fire = Fireball()
ice = IceLance()
light = LightningBolt()

# Маг учит заклинания
mage.add_spell(fire)
mage.add_spell(ice)
mage.add_spell(light)

# Воин учит только файербол (пусть будет)
warrior.add_spell(fire)

print("Маг колдует:")
print(f"Маны: {mage.mana}")

# Кастуем огненный шар
dmg = mage.cast_spell(0)
print(f"Огненный шар - урон {dmg}, осталось маны {mage.mana}")

# Кастуем ледяное копье
dmg = mage.cast_spell(1)
print(f"Ледяное копье - урон {dmg}, осталось маны {mage.mana}")

# Пробуем кастануть еще раз огненный шар (вдруг хватит?)
print("\nПробуем еще раз огненный шар:")
try:
    dmg = mage.cast_spell(0)
    print(f"Урон {dmg}, маны осталось {mage.mana}")
except ValueError as e:
    print(f"Не вышло! {e}")

# Создаем монстра
goblin = Monster(14, 16, 12, 6, 8, 4)
print(f"\nВраг: {goblin}")

# Проверка неверного класса
print("\nПроверка на дурака:")
try:
    bad = Character(10, 10, 10, 10, 10, 10, "paladin")
except ValueError as e:
    print(f"Ошибка: {e}")