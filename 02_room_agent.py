# Intelligent Room Management Agent - PEAS Framework with Class
# Original Question: 2

class RoomAgent:
    def __init__(self):
        self.peas = {
            'Performance': 'Optimize room comfort',
            'Environment': 'Room with sensors',
            'Actuators': 'Smart lights, blinds, thermostat',
            'Sensors': 'Occupancy, brightness, temperature'
        }

    def decide_action(self, occupancy, brightness, temperature):
        actions = []

        if occupancy == "occupied":
            if brightness < 400:
                actions.append("Increase brightness")
            else:
                actions.append("Brightness OK")

            if temperature < 22:
                actions.append("Increase temperature")
            elif temperature > 25:
                actions.append("Decrease temperature")
            else:
                actions.append("Temperature OK")
        else:
            actions = ["Lights OFF", "Blinds CLOSED", "Energy saving mode"]

        return actions

print("=== Intelligent Room Management Agent ===")
print()

agent = RoomAgent()

test_cases = [
    ("occupied", 200, 20),
    ("occupied", 500, 24),
    ("occupied", 350, 27),
    ("empty", 400, 23)
]

for i, (occ, bright, temp) in enumerate(test_cases, 1):
    actions = agent.decide_action(occ, bright, temp)
    print(f"Test Case {i}:")
    print(f"  Occupancy: {occ}")
    print(f"  Brightness: {bright} lux")
    print(f"  Temperature: {temp}°C")
    print(f"  Actions: {', '.join(actions)}")
    print()

print("PEAS Framework:")
for key, value in agent.peas.items():
    print(f"  {key}: {value}")

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies: None (uses only built-in Python)
#
# Run:
# python 02_room_agent.py
# ==========================================
