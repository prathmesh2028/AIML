# Smart Home Controller Agent - PEAS Framework
# Original Question: 1

def smart_home_agent(occupancy, light_level, temperature):
    PEAS = {
        'Performance': 'Comfort and energy efficiency',
        'Environment': 'Home with sensors',
        'Actuators': 'Lights, AC, Heater',
        'Sensors': 'Occupancy, Light, Temperature'
    }

    action = ""

    if occupancy == "occupied":
        if light_level < 300:
            action = "Turn ON lights"
        else:
            action = "Lights OFF (bright enough)"

        if temperature < 20:
            action += ", Turn ON heater"
        elif temperature > 26:
            action += ", Turn ON AC"
        else:
            action += ", Climate OK"
    else:
        action = "Turn OFF lights, Turn OFF AC, Turn OFF heater"

    return PEAS, action

print("=== Smart Home Controller Agent ===")
print()

inputs = [
    ("occupied", 150, 18),
    ("occupied", 400, 25),
    ("occupied", 250, 28),
    ("empty", 300, 22)
]

for i, (occ, light, temp) in enumerate(inputs, 1):
    peas, action = smart_home_agent(occ, light, temp)
    print(f"Input Set {i}:")
    print(f"  Occupancy: {occ}")
    print(f"  Light Level: {light} lux")
    print(f"  Temperature: {temp}°C")
    print(f"  Action: {action}")
    print()

print("PEAS Framework:")
peas, _ = smart_home_agent("occupied", 300, 25)
for key, value in peas.items():
    print(f"  {key}: {value}")

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies: None (uses only built-in Python)
#
# Run:
# python 01_smart_home.py
# ==========================================
