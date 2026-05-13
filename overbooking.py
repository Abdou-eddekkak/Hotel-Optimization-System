def detect_overbooking(occupancy, rooms):
    room_capacity = dict(zip(rooms["room_type"], rooms["total_rooms"]))
    issues = []

    for date, usage in occupancy.items():
        for room_type, booked in usage.items():
            capacity = room_capacity.get(room_type, 0)
            if booked > capacity:
                issues.append({
                    "date": date,
                    "room_type": room_type,
                    "booked": booked,
                    "capacity": capacity
                })
    return issues