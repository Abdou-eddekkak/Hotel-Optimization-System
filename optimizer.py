from ortools.linear_solver import pywraplp

def optimize_bookings(bookings, rooms, occupancy):
    solver = pywraplp.Solver.CreateSolver("SCIP")
    x = {}

    # Decision variables
    for i in bookings.index:
        x[i] = solver.IntVar(0, 1, f"x_{i}")

    # Room capacities
    room_capacity = dict(zip(rooms["room_type"], rooms["total_rooms"]))

    # Constraints: per day, per room type
    for date, usage in occupancy.items():
        for room_type in usage.keys():
            solver.Add(
                sum(
                    x[i]
                    for i in bookings.index
                    if bookings.loc[i, "room_type"] == room_type
                )
                <= room_capacity[room_type]
            )

    # Objective: maximize revenue
    revenue = solver.Sum(
        x[i]
        * bookings.loc[i, "price"]
        * (bookings.loc[i, "check_out"] - bookings.loc[i, "check_in"]).days
        for i in bookings.index
    )
    solver.Maximize(revenue)

    status = solver.Solve()

    accepted = []
    if status == pywraplp.Solver.OPTIMAL:
        for i in bookings.index:
            if x[i].solution_value() == 1:
                accepted.append(bookings.loc[i])
    return accepted