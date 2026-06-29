import logging

class MarketplaceService:
    def __init__(self, broker):
        self.broker = broker
        self.trade_counter = 1

    def handle_energy(self, data):

        trade = {
            "trade_id": self.trade_counter,
            "seller": data["household"],
            "energy": data["energy"],
            "amount": round(data["energy"] * 0.25, 2)
        }

        self.trade_counter += 1

        logging.info(f"Trade created: {trade}")

        print(f"Trade Created: {trade}")

        self.broker.publish("trade_created", trade)