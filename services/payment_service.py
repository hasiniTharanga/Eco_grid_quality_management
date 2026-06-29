import random
import logging
from config import RETRY_LIMIT

class PaymentService:
    def __init__(self):
        self.retry_attempts = {}

    def process_payment(self, trade):
        trade_id = trade["trade_id"]

        success = random.choice([True, False])

        if success:
            logging.info(f"Payment successful for trade {trade_id}")
            print(f"Payment Successful for Trade {trade_id}")

        else:
            self.retry_attempts[trade_id] = self.retry_attempts.get(trade_id, 0) + 1

            logging.warning(
                f"Payment failed for trade {trade_id}. Retry {self.retry_attempts[trade_id]}"
            )

            if self.retry_attempts[trade_id] >= RETRY_LIMIT:
                logging.error(f"Trade {trade_id} moved to Dead Letter Queue")
                print(f"Trade {trade_id} FAILED permanently")
                raise Exception("Payment permanently failed")

            else:
                print(f"Retrying payment for trade {trade_id}")
                self.process_payment(trade)