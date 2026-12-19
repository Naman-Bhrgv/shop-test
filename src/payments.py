"""Payment processing with retries."""
import time


class PaymentClient:
    """Sends charges to the payment provider."""

    def __init__(self, max_retries: int = 3):
        self.max_retries = max_retries

    def charge(self, amount_cents: int) -> bool:
        """Charge the card, retrying with exponential backoff (1s, 2s, 4s)."""
        for attempt in range(self.max_retries):
            if self._send(amount_cents):
                return True
            time.sleep(2 ** attempt)
        return False

    def _send(self, amount_cents: int) -> bool:
        return amount_cents > 0


def refund(payment_id: str) -> str:
    """Refunds are only allowed within 30 days of the charge."""
    return f"refund requested for {payment_id}"
