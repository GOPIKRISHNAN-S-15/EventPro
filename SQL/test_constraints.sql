USE EventProDB;
GO

-- 1. unique: must fail
INSERT INTO Attendee (FirstName, LastName, Email)
VALUES ('Test', 'User', 'gopi@gmail.com');
GO

-- 2. check: must fail
INSERT INTO Venue (VenueName, City, Capacity)
VALUES ('Test Hall', 'Karur', 0);
GO

-- 3. foreign key: must fail
INSERT INTO Event (EventName, VenueID, EventDate)
VALUES ('Test Event', 999, '2027-05-01');
GO

-- 4. default: must show 0 and Scheduled
BEGIN TRAN;

INSERT INTO Event (EventName, VenueID, EventDate)
VALUES ('Default Test', 1, '2027-05-01');

SELECT TicketsSold, Status
FROM Event
WHERE EventName = 'Default Test';

ROLLBACK;
GO
