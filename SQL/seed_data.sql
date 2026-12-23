
USE EventProDB;
GO

INSERT INTO Venue (VenueName, City, Capacity)
VALUES
('Grand Convention Hall', 'Karur', 1000),
('City Auditorium', 'Coimbatore', 800),
('Royal Palace Hall', 'Chennai', 1500),
('Green Garden', 'Trichy', 600),
('Open Air Stadium', 'Madurai', 2000),
('Sunshine Convention', 'Salem', 900),
('Metro Event Center', 'Bangalore', 1200),
('Galaxy Hall', 'Erode', 700),
('Ocean View Resort', 'Kochi', 1100),
('Elite Conference Hall', 'Hyderabad', 1300);
GO

INSERT INTO Event
(EventName, VenueID, EventDate, TicketsSold, Status)
VALUES
('Music Festival', 1, '2027-01-10', 20, 'Scheduled'),
('Tech Conference', 2, '2027-01-15', 20, 'Scheduled'),
('Cultural Fest', 3, '2027-01-20', 20, 'Scheduled'),
('Food Festival', 4, '2027-02-05', 20, 'Scheduled'),
('Sports Meet', 5, '2027-02-10', 20, 'Scheduled'),
('Business Summit', 6, '2027-02-15', 20, 'Scheduled'),
('College Fest', 7, '2027-03-01', 20, 'Scheduled'),
('Dance Competition', 8, '2027-03-05', 20, 'Scheduled'),
('Startup Expo', 9, '2027-03-10', 20, 'Scheduled'),
('Annual Conference', 10, '2027-03-15', 20, 'Scheduled');
GO

INSERT INTO Attendee (FirstName, LastName, Email)
VALUES
('Gopi', 'Krishnan', 'gopi@gmail.com'),
('Arun', 'Kumar', 'arun@gmail.com'),
('Priya', 'Sharma', 'priya@gmail.com'),
('Rahul', 'Raj', 'rahul@gmail.com'),
('Divya', 'Sri', 'divya@gmail.com'),
('Rithika', 'G', 'rithika@gmail.com'),
('Karthik', 'S', 'karthik@gmail.com'),
('Deepa', 'R', 'deepa@gmail.com'),
('Vijay', 'Kumar', 'vijay@gmail.com'),
('Anitha', 'M', 'anitha@gmail.com');
GO

INSERT INTO Vendor (VendorName, ServiceType)
VALUES
('Food World', 'Catering'),
('Sound Masters', 'Sound System'),
('Pixel Studio', 'Photography'),
('Light Works', 'Lighting'),
('Royal Decor', 'Decoration'),
('Travel Connect', 'Transportation'),
('Event Security', 'Security'),
('Digital Media', 'Marketing'),
('Stage Creators', 'Stage Setup'),
('Power Solutions', 'Electrical');
GO

INSERT INTO VendorBooking
(EventID, VendorID, BookingDate, Cost)
VALUES
(1, 1, '2027-01-05', 30000),
(2, 2, '2027-01-10', 20000),
(3, 3, '2027-01-15', 15000),
(4, 4, '2027-01-30', 18000),
(5, 5, '2027-02-05', 25000),
(6, 6, '2027-02-10', 12000),
(7, 7, '2027-02-20', 10000),
(8, 8, '2027-02-25', 14000),
(9, 9, '2027-03-01', 22000),
(10, 10, '2027-03-05', 16000);
GO

-- Generate 200 ticket records
;WITH TicketNumbers AS
(
    SELECT 1 AS Number

    UNION ALL

    SELECT Number + 1
    FROM TicketNumbers
    WHERE Number < 200
)
INSERT INTO Ticket
(EventID, AttendeeID, TicketType, Price, PurchaseDate)
SELECT
    ((Number - 1) / 20) + 1,
    ((Number - 1) % 10) + 1,
    CASE
        WHEN Number % 10 = 0 THEN 'VIP'
        ELSE 'General'
    END,
    CASE
        WHEN Number % 10 = 0 THEN 2000
        ELSE 500
    END,
    DATEADD(DAY, -(Number % 30), GETDATE())
FROM TicketNumbers
OPTION (MAXRECURSION 200);
GO

-- Verify inserted records

SELECT * FROM Venue;
SELECT * FROM Event;
SELECT * FROM Attendee;
SELECT * FROM Ticket;
SELECT * FROM Vendor;
SELECT * FROM VendorBooking;

-- Check total records in every table

SELECT 'Venue' AS TableName, COUNT(*) AS TotalRecords FROM Venue
UNION ALL
SELECT 'Event', COUNT(*) FROM Event
UNION ALL
SELECT 'Attendee', COUNT(*) FROM Attendee
UNION ALL
SELECT 'Ticket', COUNT(*) FROM Ticket
UNION ALL
SELECT 'Vendor', COUNT(*) FROM Vendor
UNION ALL
SELECT 'VendorBooking', COUNT(*) FROM VendorBooking;
GO
