import pandas as pd
from data_loader import load_data
from occupancy_analysis import calculate_daily_occupancy
from overbooking import detect_overbooking
from optimizer import optimize_bookings

def compute_total_revenue(bookings):
    total = 0
    for _, b in bookings.iterrows():
        nights = (b["check_out"] - b["check_in"]).days
        total += b["price"] * nights
    return total    

def main():
    bookings, rooms = load_data()
    occupancy = calculate_daily_occupancy(bookings)
    
    issues = detect_overbooking(occupancy, rooms)
    
    print("\nOverbooking Issues:")
    for issue in issues:
        print(issue)

    accepted = optimize_bookings(bookings, rooms, occupancy)

    original_revenue = compute_total_revenue(bookings)
    optimized_revenue = compute_total_revenue(
        pd.DataFrame(accepted)
    )

    print("\nRevenue:")
    print("Before optimization:", original_revenue)
    print("After optimization:", optimized_revenue)

    print("\nAccepted Bookings:")
    for b in accepted:
        print(b["booking_id"], b["room_type"], b["price"])

if __name__ == "__main__":
    main()

def compute_total_revenue(bookings):
    total = 0
    for _, b in bookings.iterrows():
        nights = (b["check_out"] - b["check_in"]).days
        total += b["price"] * nights
    return total    
