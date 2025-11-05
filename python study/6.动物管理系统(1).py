allow_animal = {'狮子', '老虎', '熊猫', '猴子'}


def valid_animal_type(func):
    def wrapper(*args, **kwargs):
        animal = args[1]
        if animal not in allow_animal:
            print(f"动物园不允许饲养{animal},只允许饲养{allow_animal}")
            return False
        return func(*args, **kwargs)
    return wrapper


class Zoo:

    def __init__(self):
        self.animals = []      #放所有的动物
        self.enclosures = {}  # 字典存储数据 key是围栏，value是动物

    @valid_animal_type
    def add_animal(self, animal, enclosures_id):
        self.animals.append(animal)  # 添加到动物列表
        if enclosures_id not in self.enclosures:
            self.enclosures[enclosures_id] = []  # 初始化围栏
        self.enclosures[enclosures_id].append(animal)
        return f'当前动物园，所有的动物：{self.animals}\n当前动物园，围栏中映射的动物都有{self.enclosures}'

    def count_every_kind_of_animal_amount(self):
        count = {}
        for animal in self.animals:
            count[animal] = count.get(animal, 0) + 1
        return count

    # 实例方法：获取围栏中的动物
    def get_enclosure_animals(self, enclosure_id):
        return self.enclosures.get(enclosure_id, [])

    # 类方法：创建一个预设动物园
    @classmethod
    def create_default_zoo(cls):
        zoo = cls()    #cls()等同于 Zoo()
        zoo.add_animal("狮子", "A1")
        zoo.add_animal("老虎", "A1")
        zoo.add_animal("熊猫", "B2")
        zoo.add_animal("猴子", "C3")
        print(f"当前动物园，所有的动物：{zoo.animals}")
        print(f"当前动物园，围栏中映射的动物都有{zoo.enclosures}")
        return zoo

    def calculate_every_kind_of_animal_food_cost(self, animal, days=1):    #动物每天的开销
        cost_table = {
            "狮子": 500,
            "老虎": 450,
            "熊猫": 300,
            "猴子": 100
        }
        return cost_table.get(animal, 0) * days


######################################################
# zoos = Zoo()
# zoos.add_animal("狮子", "A1")
# zoos.add_animal("老虎", "A1")
# zoos.add_animal("熊猫", "B2")
# result = zoos.add_animal("猴子", "C3")
# print(result)

######################################################

# zoos = Zoo.create_default_zoo()

######################################################

#非法的动物，不允许进入到动物源
# zoos.add_animal("兔子", "A1")
# zoos.add_animal("长颈鹿", "A1")

# # 添加新动物
# zoos.add_animal("猴子", "C3")
# results = zoos.add_animal("熊猫", "B2")
# print(results)

# # 统计动物数量
# print("动物统计:", zoos.count_every_kind_of_animal_amount())

# # 获取围栏中的动物
# print("围栏B2中的动物:", zoos.get_enclosure_animals("B2"))

# # 计算喂养成本
# print("喂养狮子3天的成本:", Zoo().calculate_every_kind_of_animal_food_cost("狮子", 2))







