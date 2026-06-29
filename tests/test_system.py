from broker.event_broker import EventBroker
from services.iot_service import IoTService


def test_broker_creation():
    broker = EventBroker()
    assert broker is not None


def test_iot_generation():
    broker = EventBroker()
    iot = IoTService(broker)

    assert iot is not None