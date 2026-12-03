# This file reads records from each table for the manage page
import sqlite3
from search_functions import DB_FILE

def read_tickets(first_name, last_name, route_number=None):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT k.Ticket_ID, t.Route_Number FROM Tickets k "
                       "JOIN Passengers p ON p.Passenger_ID = k.Passenger_ID "
                       "JOIN Trips t ON t.Trip_ID = k.Trip_ID "
                       "WHERE p.First_Name = ? AND p.Last_Name = ? AND (? IS NULL OR t.Route_Number = ?) "
                       "ORDER BY k.Ticket_ID DESC",
                       (first_name, last_name, route_number, route_number))
        return cursor.fetchall()
    finally:
        conn.close()

def read_schedules(route_number, stop_number=None, stop_order=None, schedule_arrival_time=None):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT sc.Schedule_ID, s.Stop_Name, sc.Stop_Order, sc.Schedule_Arrival_Time FROM Schedules sc "
                       "JOIN Stops s ON s.Stop_Number = sc.Stop_Number "
                       "WHERE sc.Route_Number = ? AND (? IS NULL OR sc.Stop_Number = ?) "
                       "AND (? IS NULL OR sc.Stop_Order = ?) AND (? IS NULL OR sc.Schedule_Arrival_Time = ?) "
                       "ORDER BY sc.Schedule_Arrival_Time, sc.Stop_Order",
                       (route_number, stop_number, stop_number, stop_order, stop_order,
                        schedule_arrival_time, schedule_arrival_time))
        return cursor.fetchall()
    finally:
        conn.close()

def read_stops(stop_name):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT Stop_Number, Stop_Name, Latitude, Longitude, Is_Active FROM Stops "
                       "WHERE Stop_Name LIKE ? ORDER BY Stop_Name", ("%" + stop_name + "%",))
        return cursor.fetchall()
    finally:
        conn.close()

def read_trips(route_number=None, vehicle_id=None, driver_id=None, start_time=None):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT Trip_ID, Route_Number, Vehicle_ID, Driver_ID, Start_Time, End_Time, "
                       "Actual_Start_Time, Actual_End_Time FROM Trips "
                       "WHERE (? IS NULL OR Route_Number = ?) AND (? IS NULL OR Vehicle_ID = ?) "
                       "AND (? IS NULL OR Driver_ID = ?) AND (? IS NULL OR Start_Time = ?) "
                       "ORDER BY Start_Time, Trip_ID",
                       (route_number, route_number, vehicle_id, vehicle_id,
                        driver_id, driver_id, start_time, start_time))
        return cursor.fetchall()
    finally:
        conn.close()

def read_vehicles(vehicle_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT Vehicle_ID, Capacity FROM Vehicles WHERE Vehicle_ID = ?", (vehicle_id,))
        return cursor.fetchall()
    finally:
        conn.close()

def read_drivers(first_name, last_name):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT Driver_ID, Shift_Start_Time, Shift_End_Time FROM Drivers "
                       "WHERE First_Name = ? AND Last_Name = ? ORDER BY Driver_ID", (first_name, last_name))
        return cursor.fetchall()
    finally:
        conn.close()

def read_gps_records(vehicle_id, timeStamp=None):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT GPS_Record_ID, TimeStamp, Latitude, Longitude FROM GPS_Records "
                       "WHERE Vehicle_ID = ? AND (? IS NULL OR TimeStamp = ?) ORDER BY TimeStamp DESC",
                       (vehicle_id, timeStamp, timeStamp))
        return cursor.fetchall()
    finally:
        conn.close()
