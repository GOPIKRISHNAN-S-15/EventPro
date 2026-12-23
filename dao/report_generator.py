from collections import Counter, defaultdict


class ReportGenerator:
    @staticmethod
    def get_top_grossing_events(tickets, top_n):
        totals = defaultdict(float)
        for t in tickets:
            if not t.refunded:
                totals[t.event] += float(t.price)
        ranked = sorted(totals.items(), key=lambda row: row[1], reverse=True)
        return ranked[:max(top_n, 0)]

    @staticmethod
    def get_venues_near_capacity(events, threshold_percent):
        return [e for e in events
                if e.tickets_sold / e.venue.capacity * 100 > threshold_percent]

    @staticmethod
    def get_vendor_utilization(bookings):
        return Counter(b.vendor.vendor_name for b in bookings).most_common()

    @staticmethod
    def get_monthly_ticket_sales(tickets):
        months = Counter(t.purchase_date.strftime("%Y-%m") for t in tickets)
        return dict(sorted(months.items()))

    @staticmethod
    def get_event_profitability(events, tickets, bookings):
        profit = {e.event_id: 0.0 for e in events}
        for t in tickets:
            if t.event.event_id in profit and not t.refunded:
                profit[t.event.event_id] += float(t.price)
        for b in bookings:
            if b.event.event_id in profit:
                profit[b.event.event_id] -= float(b.cost)
        return profit

    @staticmethod
    def get_repeat_attendees(tickets, min_events):
        attended = defaultdict(set)
        for t in tickets:
            attended[t.attendee].add(t.event.event_id)
        return [a for a, events in attended.items() if len(events) > min_events]
