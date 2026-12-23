use("EventProDB");

// clear old sample data so re-runs don't duplicate it
db.event_feedback.deleteMany({});
db.activity_logs.deleteMany({});

db.event_feedback.insertMany([
    {
        event_id: 1,
        attendee_id: 1,
        rating: 5,
        comments: "Excellent music festival",
        submitted_at: new Date()
    },
    {
        event_id: 2,
        attendee_id: 2,
        rating: 4,
        comments: "Good technical sessions",
        submitted_at: new Date()
    },
    {
        event_id: 3,
        attendee_id: 3,
        rating: 5,
        comments: "Wonderful cultural event",
        submitted_at: new Date()
    }
]);

db.activity_logs.insertMany([
    {
        event_id: 1,
        action: "Event Created",
        description: "Music Festival was created",
        created_at: new Date()
    },
    {
        event_id: 2,
        action: "Ticket Booking",
        description: "A ticket was booked for Tech Conference",
        created_at: new Date()
    },
    {
        event_id: 3,
        action: "Vendor Booking",
        description: "A vendor was assigned to Cultural Fest",
        created_at: new Date()
    }
]);

console.log(db.event_feedback.find().toArray());
console.log(db.activity_logs.find().toArray());