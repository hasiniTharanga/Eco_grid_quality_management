import random
import logging

class IoTService:
    def __init__(self, broker):
        self.broker = broker

    def generate_energy(self):
        energy = round(random.uniform(1, 10), 2)

        if energy < 0:
            raise ValueError("Invalid energy reading")

        data = {
            "household": "House-101",
            "energy": energy
        }

        logging.info(f"Generated IoT data: {data}")

        self.broker.publish("energy_generated", data)