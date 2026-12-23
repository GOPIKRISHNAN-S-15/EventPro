use("EventProDB");

const existing = db.getCollectionNames();

if (!existing.includes("event_feedback")) {
    db.createCollection("event_feedback");
}
if (!existing.includes("activity_logs")) {
    db.createCollection("activity_logs");
}

console.log(db.getCollectionNames());