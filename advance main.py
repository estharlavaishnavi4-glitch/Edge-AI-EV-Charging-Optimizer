
print("SMART EV CHARGING OPTIMIZER")
print("--------------------------------")

ev_data = [
    {"name": "EV1", "battery": 15},
    {"name": "EV2", "battery": 45},
    {"name": "EV3", "battery": 85}
]

total_capacity = 6
remaining_power = total_capacity

for ev in ev_data:

    if ev["battery"] <= 30:
        priority = "High"
        requested_power = 3

    elif ev["battery"] <= 70:
        priority = "Medium"
        requested_power = 3

    else:
        priority = "Low"
        requested_power = 0

    allocated_power = min(requested_power, remaining_power)
    remaining_power -= allocated_power

    status = "CHARGING" if allocated_power > 0 else "WAITING"

    print("\nVehicle:", ev["name"])
    print("Battery:", ev["battery"], "%")
    print("Priority:", priority)
    print("Power Allocated:", allocated_power, "kW")
    print("Status:", status)

print("\n--------------------------------")
print("Total Station Capacity:", total_capacity, "kW")
print("Unused Power:", remaining_power, "kW")
