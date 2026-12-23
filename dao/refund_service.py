import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

from exception.errors import RefundProcessingError


class RefundService:
    def __init__(self, pay_back=None, retries=2):
        # pay_back stands in for the payment gateway call
        self._pay_back = pay_back or (lambda ticket: None)
        self._retries = retries

    def process_bulk_refund(self, tickets):
        summary = {"success": [], "failed": []}
        with ThreadPoolExecutor(max_workers=5) as pool:
            jobs = {pool.submit(self._refund_one, t): t for t in tickets}
            for job in as_completed(jobs):
                ticket_id = jobs[job].ticket_id
                try:
                    job.result()
                    summary["success"].append(ticket_id)
                except RefundProcessingError as e:
                    logging.error(e)
                    summary["failed"].append(ticket_id)
        return summary

    def _refund_one(self, ticket):
        for attempt in range(self._retries + 1):
            try:
                self._pay_back(ticket)
                return ticket.refund()
            except Exception as e:
                if attempt == self._retries:
                    raise RefundProcessingError(
                        f"Refund failed for ticket {ticket.ticket_id}: {e}") from e
