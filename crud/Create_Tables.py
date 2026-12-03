import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sqlite3
from search_functions import DB_FILE


conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Routes (
        Route_Number INTEGER PRIMARY KEY AUTOiNCREMENT 
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Stops (
        Stop_Number INTEGER PRIMARY KEY,
        Stop_Name TEXT NOT NULL,
        Latitude REAL CHECK (Latitude BETWEEN -90 AND 90),
        Longitude REAL CHECK (Longitude BETWEEN -180 AND 180),
        Is_Active NUMERIC CHECK (Is_Active IN (0, 1))
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Schedules (
        Schedule_ID INTEGER PRIMARY KEY,
        Stop_Number INTEGER,
        Route_Number INTEGER,
        Stop_Order INTEGER CHECK (Stop_Order > 0),
        Schedule_Arrival_Time NUMERIC,
        FOREIGN KEY (Stop_Number) REFERENCES Stops(Stop_Number),
        FOREIGN KEY (Route_Number) REFERENCES Routes(Route_Number)
 );
   ''' )
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Trips (
        Trip_ID INTEGER PRIMARY KEY,
        Route_Number INTEGER,
        Vehicle_ID INTEGER,
        Driver_ID INTEGER,
        Start_Time NUMERIC,
        End_Time NUMERIC,
        Actual_Start_Time NUMERIC,
        Actual_End_Time NUMERIC,
        CHECK (End_Time > Start_Time),
        FOREIGN KEY (Route_Number) REFERENCES Routes(Route_Number),
        FOREIGN KEY (Vehicle_ID) REFERENCES Vehicles(Vehicle_ID),
        FOREIGN KEY (Driver_ID) REFERENCES Drivers(Driver_ID)
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Tickets (
        Ticket_ID INTEGER PRIMARY KEY,
        Trip_ID INTEGER NOT NULL,
        Passenger_ID INTEGER NOT NULL,
        FOREIGN KEY (Trip_ID) REFERENCES Trips(Trip_ID),
        FOREIGN KEY (Passenger_ID) REFERENCES Passengers(Passenger_ID)
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Vehicles (
        Vehicle_ID INTEGER PRIMARY KEY,
        Capacity INTEGER CHECK (Capacity > 0)
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Drivers (
        Driver_ID INTEGER PRIMARY KEY,
        First_Name TEXT NOT NULL,
        Last_Name TEXT NOT NULL,
        Shift_Start_Time NUMERIC,
        Shift_End_Time NUMERIC
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Passengers (
        Passenger_ID INTEGER PRIMARY KEY,
        First_Name TEXT NOT NULL,
        Last_Name TEXT NOT NULL
);
''')
conn.commit()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS GPS_Records (
        GPS_Record_ID INTEGER PRIMARY KEY,
        Vehicle_ID INTEGER,
        TimeStamp NUMERIC,
        Latitude REAL,
        Longitude REAL,
        FOREIGN KEY (Vehicle_ID) REFERENCES Vehicles(Vehicle_ID)
);
''')
conn.commit()


