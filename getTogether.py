from datetime import time
from person import Person, Day
from timeslot import Freetime

#testing

alice = Person("Alice")

morning_slot = Freetime(
    start_time=time(9,0),
    end_time=time(11,0),
    day=Day.MON,
    date_num=15,
    comment="avail"
)

afternoon_slot = Freetime(  # You're missing this variable!
    start_time=time(14, 0),
    end_time=time(16, 0),
    day=Day.MON,
    date_num=15,
    comment="Afternoon available"
)

# Add slots to Alice's schedule
alice.add_timeslot(Day.MON, morning_slot)
alice.add_timeslot(Day.MON, afternoon_slot)


# Test: Print Alice's Monday schedule
monday_schedule = alice.weekly_schedule[Day.MON.value]
print(f"{alice.get_name()}'s Monday schedule:")
for slot in monday_schedule:
    print(f"  {slot.start_time} - {slot.end_time}: {slot.comment}")