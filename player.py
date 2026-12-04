class Player:
    # define data types
    # name: str
    # role: str
    # health: int
    # armor (shield): float (to be a percentage)
    # is_alive: bool

    def __init__(self, name: str):
        self.name = name
        self.points = 0
        self.health = 100
        self.armor = 10.0
        self.is_alive = True

    def take_damage(self, damage: int):
        # self is the first argument bc you need to have an instance of the class in order to call this function
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print(f'{self.name} took fatal damage!')
        else:
            print(f'{self.name} took {damage} points of damage!')

