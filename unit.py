from abc import ABC, abstractmethod

# Базовый класс для всех юнитов
class Unit(ABC):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        # Характеристики
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma
        
        # Для заклинаний (добавил в 3 модуле)
        self.spells = []
        self.mana = 0

    # Абстрактные методы - заставим дочерние классы их реализовать
    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass

    # Добавляем заклинание в список
    def add_spell(self, spell):
        self.spells.append(spell)

    # Применяем заклинание по индексу
    def cast_spell(self, index):
        if index < 0 or index >= len(self.spells):
            raise IndexError("Нет такого заклинания")
        
        spell = self.spells[index]
        
        # Хватит ли маны
        if self.mana < spell.mana_cost:
            raise ValueError(f"Маны не хватает! Нужно {spell.mana_cost}, а есть {self.mana}")
        
        # Тратим ману и кастуем
        self.mana -= spell.mana_cost
        return spell.cast()


# Класс персонажа - самый главный
class Character(Unit):
    # Какие классы бывают
    VALID_CLASSES = ['warrior', 'mage', 'hunter']  

    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma, character_class):
        # Вызываем конструктор родителя
        super().__init__(strength, dexterity, constitution, wisdom, intelligence, charisma)
        
        # Проверяем, правильный ли класс передан
        if character_class not in self.VALID_CLASSES:
            raise ValueError(f"Класса {character_class} не существует")
        
        self.character_class = character_class
        
        # Сразу считаем и сохраняем все характеристики
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health  
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana  

    # ХП считаем по формуле из задания
    def calculate_max_health(self):
        # телосложение * 10 + сила // 2
        return self.constitution * 10 + self.strength // 2

    # Урон зависит от класса
    def calculate_damage(self):
        if self.character_class == 'warrior':
            return int(self.strength * 2.2) + self.constitution // 3
        elif self.character_class == 'mage':
            return int(self.intelligence * 2.5) + self.wisdom // 2
        elif self.character_class == 'hunter':
            return int(self.dexterity * 1.9) + self.strength // 3
        else:
            return 0  

    # Защита тоже от класса зависит
    def calculate_defense(self):
        if self.character_class == 'warrior':
            return int(self.constitution * 1.8) + self.strength // 4
        elif self.character_class == 'mage':
            return int(self.wisdom * 1.3) + self.intelligence // 6
        elif self.character_class == 'hunter':
            return int(self.dexterity * 1.6) + self.constitution // 5
        else:
            return 0

    # Максимальная мана по формулам из 3 модуля
    def calculate_max_mana(self):
        if self.character_class == 'warrior':
            return self.intelligence + self.strength // 2
        elif self.character_class == 'mage':
            return self.intelligence * 3 + self.wisdom
        elif self.character_class == 'hunter':
            return int(self.dexterity * 1.5) + self.wisdom // 2
        else:
            return 0

    # Для удобного вывода в консоль
    def __str__(self):
        return f"{self.character_class}: {self.current_health}/{self.max_health} ХП, {self.mana}/{self.max_mana} маны, урон {self.damage}, защита {self.defense}"


# Монстр
class Monster(Unit):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        super().__init__(strength, dexterity, constitution, wisdom, intelligence, charisma)
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()

    # Формулы для монстра
    def calculate_max_health(self):
        return self.constitution * 8 + self.strength // 3

    def calculate_damage(self):
        return self.strength * 2 + self.constitution // 5

    def calculate_defense(self):
        return int(self.constitution * 1.2) + self.strength // 5

    def __str__(self):
        return f"Монстр: {self.current_health}/{self.max_health} ХП, урон {self.damage}, защита {self.defense}"