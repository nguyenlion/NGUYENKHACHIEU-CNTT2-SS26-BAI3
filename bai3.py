from abc import ABC,abstractmethod
class Champion(ABC) :
    def __init__(self,champion_id :str,name :str,base_hp :int,base_atk :int):
        self.champion_id=champion_id
        self.name=name
        self.base_hp=base_hp
        self.base_atk=base_atk
    @abstractmethod
    def calculate_skill_damage(self):
        pass
    @abstractmethod
    def get_he(self):
        pass
    def get_combat_power(self):
        return self.base_hp+ (self.calculate_skill_damage()*1.5)
    def __add__(self, other):
        if isinstance(other, Champion) :
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance (other,(int,float)):
            return self.get_combat_power() + other
        return NotImplementedError
    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()
    def display_info(self):
        if self.get_he()=='Warrior':
            status=f'Armor {self.shield_bonus}'
        else:
            status=f'Mana {self.ability_power}'
        print(f"{self.champion_id} {self.name}  {self.get_he()} {self.base_hp} {self.base_atk} {status} {self.get_combat_power()}")
class Warrior(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int,shield_bonus :int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus=shield_bonus
    def calculate_skill_damage(self):
        return self.base_atk+self.shield_bonus
    def get_he(self):
        return 'Warrior'
class Mage(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int,ability_power:float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power=ability_power
    def calculate_skill_damage(self):
        return self.base_atk*self.ability_power
    def get_he(self):
        return "Mage"
def display(lst):
    print("Mã     | Tên tướng            | Hệ       | HP    | ATK   | Chỉ số riêng      | Chiến lực")
    for i in lst:
        i.display_info()
database=[
    Warrior("WAR01  ","Rikkei Knight ",1200 ,150 ,150),
    Warrior("WAR02   ","Steel Guardian",1500   ,200  ,200),
    Mage("MAG01  ","Rikkei Wizard ",800,500  ,250 )
]
def find_champion(champion_id):
    for champion in database:
        if champion.champion_id.strip() == champion_id.strip():
            return champion
    return None
def add_champion():
    print("1. Warrior")
    print("2. Mage")
    choice = input("Chọn hệ: ")
    champion_id = input("Nhập mã tướng: ")
    if find_champion(champion_id):
        print("Mã tướng đã tồn tại")
        return
    name = input("Nhập tên tướng: ")
    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))
    if hp <= 0:
        hp = 100
    if atk <= 0:
        atk = 100
    match choice:
        case "1":
            armor = int(input("Nhập Armor: "))
            champion = Warrior(champion_id,name,hp,atk,armor)
            database.append(champion)
            print("Thêm tướng Warrior thành công")
            print(f"Mã: {champion.champion_id} | Tên: {champion.name} | Chiến lực: {champion.get_combat_power()}")
        case "2":
            ability_power = float(input("Nhập Mana: "))
            champion = Mage(champion_id,name,hp,atk,ability_power)
            database.append(champion)
            print("Thêm tướng Mage thành công")
            print(f"Mã: {champion.champion_id} | Tên: {champion.name} | Chiến lực: {champion.get_combat_power()}")
        case _:
            print("Lựa chọn không hợp lệ")
def compare_champion():
    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")
    champion1 = find_champion(id1)
    champion2 = find_champion(id2)
    if not champion1:
        print(f"Mã tướng {id1} không hợp lệ")
        return
    if not champion2:
        print(f"Mã tướng {id2} không hợp lệ")
        return
    print(f"{champion1.champion_id} - {champion1.name} | Chiến lực: {champion1.get_combat_power()}")
    print(f"{champion2.champion_id} - {champion2.name} | Chiến lực: {champion2.get_combat_power()}")
    if champion1 > champion2:
        print(f"Kết quả: {champion1.champion_id} - {champion1.name} mạnh hơn {champion2.champion_id} - {champion2.name}")
    else:
        print(f"Kết quả: {champion2.champion_id} - {champion2.name} mạnh hơn {champion1.champion_id} - {champion1.name}")
def calculate_team_power():
    ids = input("Nhập danh sách mã tướng cách nhau bằng dấu phẩy: ").split(",")
    team = []
    for champion_id in ids:
        champion = find_champion(champion_id.strip())
        if champion:
            team.append(champion)
        else:
            print(f"Mã tướng {champion_id.strip()} không hợp lệ bỏ qua")
    if len(team) == 0:
        print("Không có tướng hợp lệ")
        return
    for index, champion in enumerate(team, start=1):
        print(f"{index}.{champion.champion_id} - {champion.name} | Chiến lực: {champion.get_combat_power()}")
    total_power = 0
    for champion in team:
        total_power = champion + total_power
    print(f"Tổng chiến lực đội hình: {total_power}")
    while True:
        print("===== Hệ Thống Quản Lý Đội Hình Auto-Battler =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                display(database)
            case "2":
                add_champion()
            case "3":
                compare_champion()
            case "4":
                calculate_team_power()
            case "5":
                print("Cảm ơn bạn đã sử dụng")
                break
            case _:
                print("Lựa chọn không hợp lệ")
                break