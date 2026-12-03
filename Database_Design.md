# Public Transportation Management Database: Design

## 1. Requirements

Our database runs a city bus system and keeps track of the people who ride it.

What it needs to store:
- Routes, and the stops on each route in order, with the time the bus should get to each one
- Stops, where they are, and whether they are still in use
- Buses and how many people each one can hold
- Drivers and when their shifts start and end
- Trips, which is one bus and one driver running a route at a set time. We also save when the trip actually started and ended.
- Passengers and the tickets they buy for trips
- GPS readings from each bus

What users can do:
- Log in (`login.py`) and then pick search, manage data, or reports from the main menu
- Look up a ticket, a passenger's trips, the stops and times on a route, or the buses that come to a stop
- Add, view, edit and delete tickets, routes, stops, trips, buses, drivers and GPS records
- See reports for late buses, the busiest stops, how many riders each route has, and how much each bus is used
- Find the shortest route and the fastest trip between two stops (on the Reports screen and in `Advanced_Queries.sql`)

Rules:
- Every ticket has one passenger and one trip. Every trip has one route, one bus and one driver.
- You can't delete a stop, bus, driver or trip if other records still use it.
- IDs are given out automatically.

## 2. Entities and relationships (ER diagram: `transit_er_diagram.drawio`)

| Relationship | Type | Linked by |
|---|---|---|
| Route visits Stop | many-to-many | Schedules (Stop_Order, arrival time) |
| Route has Trips | one-to-many | Trips.Route_Number |
| Bus runs Trips | one-to-many | Trips.Vehicle_ID |
| Driver drives Trips | one-to-many | Trips.Driver_ID |
| Trip has Tickets | one-to-many | Tickets.Trip_ID |
| Passenger buys Tickets | one-to-many | Tickets.Passenger_ID |
| Bus sends GPS Records | one-to-many | GPS_Records.Vehicle_ID |

## 3. Tables (`Create_Tables.py`)

Primary keys are **bold** and foreign keys are *italic*.

- Routes(**Route_Number**)
- Stops(**Stop_Number**, Stop_Name NOT NULL, Latitude, Longitude, Is_Active)
- Schedules(**Schedule_ID**, *Stop_Number* → Stops, *Route_Number* → Routes, Stop_Order, Schedule_Arrival_Time)
- Vehicles(**Vehicle_ID**, Capacity)
- Drivers(**Driver_ID**, First_Name NOT NULL, Last_Name NOT NULL, Shift_Start_Time, Shift_End_Time)
- Trips(**Trip_ID**, *Route_Number* → Routes, *Vehicle_ID* → Vehicles, *Driver_ID* → Drivers, Start_Time, End_Time, Actual_Start_Time, Actual_End_Time)
- Passengers(**Passenger_ID**, First_Name NOT NULL, Last_Name NOT NULL)
- Tickets(**Ticket_ID**, *Trip_ID* → Trips, *Passenger_ID* → Passengers)
- GPS_Records(**GPS_Record_ID**, *Vehicle_ID* → Vehicles, TimeStamp, Latitude, Longitude)

Names can't be empty, and a ticket has to have a trip and a passenger. We also added CHECK rules so latitude stays between -90 and 90, longitude stays between -180 and 180, Is_Active is only 0 or 1, Stop_Order is more than 0, a trip ends after it starts, and a bus holds more than 0 people.

Every primary key is an `INTEGER PRIMARY KEY`, so SQLite picks the next number if you don't give one. Routes uses `AUTOINCREMENT`. Every relationship has a foreign key, and the app checks them before it deletes something another record still uses.

## 4. Normalization

First normal form: each column holds one value. A route doesn't have a list of stops in one column, and a trip doesn't have columns like passenger1 and passenger2. Instead, each stop on a route is its own row in Schedules, and each rider on a trip is its own row in Tickets. Every table has a primary key.

Second normal form: every table's primary key is just one column, so nothing can depend on only part of the key.

Third normal form (and BCNF): no column depends on another column that isn't the key.
- A ticket only stores Trip_ID and Passenger_ID. We get the route, bus, times and passenger name with joins instead of copying them onto the ticket. That way, if a trip time or a name changes, every ticket shows the change.
- A trip stores the IDs of its route, bus and driver. It doesn't store the driver's name or the bus capacity.
- Schedules stores Stop_Number. The stop's name and location are only in Stops.
- Everything depends only on the primary key, so it's in BCNF too.

We needed the Schedules table because a route has many stops and a stop can be on many routes. Putting a list of stops on Routes (or routes on Stops) would break 1NF. Schedules fixes that, and it's also where the stop order and arrival time go, since those depend on both the route and the stop.

We don't store how late a bus is. It's worked out from Start_Time and Actual_Start_Time when you run the query (see the `v_trip_status` view), so it always matches the times.

## 5. Indexes and views

These are in `Advanced_Queries.sql`. There are 7 indexes on the foreign keys and the columns we search by, and 3 views: `v_trip_status`, `v_ticket_details` and `v_route_stops`. SQLite doesn't have stored procedures, so the functions in `Insert_Data.py`, `Update_Data.py` and `Delete_Data.py` do that job. Each one runs one statement with parameters.
