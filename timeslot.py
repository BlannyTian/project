from enum import Enum
from datetime import time, date

class Day(Enum):
    MON = "Monday"
    TUE = "Tuesday"
    WED = "Wednesday"
    THU = "Thursday"
    FRI = "Friday"
    SAT = "Saturday"
    SUN = "Sunday"

# color schemes to be implemented: green for mutual free time


class Freetime:  # this will only be defined for freetimes
    def __init__(self, start_time, end_time, day, date_num, comment=""):
        self.start_time = start_time 
        self.end_time = end_time #these are struct times
        self.day = day # day of the week
        self.date_num = date_num # int day of the month
        self.comment = comment # users can comment this slot for more specification eg: might need to leave 20min early




