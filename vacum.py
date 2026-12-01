# Python program to demonstrate intelligent agents by implementing a simple reflex agent 
# (e.g., Vacuum Cleaner Agent).


import time
print("Vacuum Cleaner")
print("Start")

rooms = [{'clean': True}, {'clean': False}]

for i, room in enumerate(rooms):
    if room['clean']:
        print(f"Room {i + 1} is already clean.")
        time.sleep(3)
        print("Move to next room.")
    else:
        print(f"Room {i + 1} is cleaning.")
        time.sleep(4) 
        room['clean'] = True
        print(f"Room {i + 1} cleaned.")
    if i== len(rooms)-1:
        print("Stop")