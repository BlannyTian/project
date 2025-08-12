from enum import Enum

class Day(Enum):
    MON = 0
    TUE = 1
    WED = 2
    THU = 3
    FRI = 4
    SAT = 5
    SUN = 6

class Person:
    def __init__(self, name=""):
        self.name = name
        # 2D list: 7 days, each day has list of timeslots
        self.weekly_schedule = [[] for _ in range(7)]
    
    def get_name(self):
        return self.name
    
    def set_name(self, new_name):
        self.name = new_name
    
    def add_timeslot(self, day_enum, timeslot):
        day_index = day_enum.value
        self.weekly_schedule[day_index].append(timeslot)


