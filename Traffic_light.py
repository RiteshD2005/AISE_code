# Write a Python program to demonstrate intelligent agents by implementing a simple reflex agent (e.g., Traffic system /Lfit operation).

def trafic_light(signal):
    if signal == "red":
        return "stop"
    elif signal == "yellow":
        return "slow down"
    elif signal == "green":
        return "go"
    else:
        return "invalid signal"

signal = input("Enter Traffic Signal (red/yellow/green): ")
print(f"Traffic Signal: {signal}")
print(f"Agent Action: {trafic_light(signal.lower())}")