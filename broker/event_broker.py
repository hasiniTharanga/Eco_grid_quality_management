from collections import defaultdict
import logging

class EventBroker:
    def __init__(self):
        self.subscribers = defaultdict(list)
        self.dead_letter_queue = []

    def subscribe(self, event_type, handler):
        self.subscribers[event_type].append(handler)

    def publish(self, event_type, data):
        logging.info(f"Publishing event: {event_type} -> {data}")

        if event_type in self.subscribers:
            for handler in self.subscribers[event_type]:
                try:
                    handler(data)
                except Exception as e:
                    logging.error(f"Event failed: {e}")
                    self.dead_letter_queue.append({
                        "event": event_type,
                        "data": data,
                        "error": str(e)
                    })