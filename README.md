# Smart Hotel Booking Optimization System

## Overview
This project simulates a hotel booking system and applies optimization techniques
to maximize revenue while respecting room capacity constraints.

## Features
- Loads real-like booking and room data from CSV files
- Computes daily occupancy per room type
- Detects overbooking situations
- Uses Google OR-Tools to select optimal bookings
- Compares revenue before and after optimization

## Technologies
- Python
- Pandas
- Google OR-Tools

## Optimization Model
- Decision variable: accept or reject each booking
- Constraints: room capacity per day and room type
- Objective: maximize total booking revenue

## How to Run
```bash
pip install -r requirements.txt
python src/main.py
