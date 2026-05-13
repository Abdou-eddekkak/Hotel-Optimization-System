import pandas as pd

def load_data():
    booking = pd.read_csv('data/bookings.csv', parse_dates=["check_in", "check_out"])
    rooms = pd.read_csv("data/rooms.csv")
    return booking, rooms