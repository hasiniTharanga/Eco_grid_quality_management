from broker.event_broker import EventBroker
from services.iot_service import IoTService
from services.marketplace_service import MarketplaceService
from services.payment_service import PaymentService

import logger_config

broker = EventBroker()

iot_service = IoTService(broker)
marketplace_service = MarketplaceService(broker)
payment_service = PaymentService()

broker.subscribe("energy_generated", marketplace_service.handle_energy)
broker.subscribe("trade_created", payment_service.process_payment)

print("EcoGrid Energy Simulation Started")
print("--------------------------------")

for _ in range(5):
    iot_service.generate_energy()