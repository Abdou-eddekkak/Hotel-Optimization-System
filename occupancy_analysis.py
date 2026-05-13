import pandas as pd

def calculate_daily_occupancy(bookings):
    dates = pd.date_range(
        start=bookings["check_in"].min(),
        end=bookings["check_out"].max()
    )

    occupancy = {}

    for date in dates:
        active = bookings[
            (bookings["check_in"] <= date) &
            (bookings["check_out"] > date)
        ]
        occupancy[date.strftime("%Y-%m-%d")] = active.groupby("room_type").size().to_dict()

    return occupancy