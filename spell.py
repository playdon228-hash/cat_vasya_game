from abc import ABC, abstractmethod

# Заклинание - абстрактный класс
class Spell(ABC):
    def __init__(self, name, damage, mana_cost):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        pass

# Огненный шар
class Fireball(Spell):
    def __init__(self):
        super().__init__("Огненный шар", 35, 15)
    
    def cast(self):
        return self.damage

# Ледяное копье
class IceLance(Spell):
    def __init__(self):
        super().__init__("Ледяное копье", 25, 10)
    
    def cast(self):
        return self.damage

# Молния
class LightningBolt(Spell):
    def __init__(self):
        super().__init__("Удар молнии", 40, 20)
    
    def cast(self):
        return self.damage