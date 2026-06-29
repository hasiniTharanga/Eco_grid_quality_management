# EcoGrid Quality Management

A lightweight energy simulation for peer-to-peer energy trading using an event-driven architecture.

## Overview

This project simulates an eco-grid energy marketplace with three core components:

- `IoTService`: generates synthetic energy readings from a household.
- `MarketplaceService`: creates energy trades when new energy is published.
- `PaymentService`: processes payments for completed trades with retry logic.
- `EventBroker`: routes events between services and captures failed delivery attempts.

The simulation runs in `main.py` and logs system activity to `logs/system.log` via `logger_config.py`.

## Project Structure

- `main.py`: application entrypoint and simulation loop.
- `config.py`: retry and payment configuration constants.
- `logger_config.py`: logging setup for the system.
- `broker/event_broker.py`: simple publish/subscribe event broker implementation.
- `services/iot_service.py`: energy generation service.
- `services/marketplace_service.py`: trade creation service.
- `services/payment_service.py`: payment processing service with retry handling.
- `tests/test_system.py`: basic unit tests for core components.

## Requirements

- Python 3.8+

## Setup

1. Clone the repository.
2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install any dependencies if needed. This project currently uses only Python standard library modules.

## Running the Simulation

From the repository root:

```bash
python main.py
```

The script simulates energy generation 5 times and publishes events through the broker.

## Logging

Log output is written to:

- `logs/system.log`

The logger records event publishing, trade creation, payment success, retries, and permanent failures.

## Tests

Run the basic tests with:

```bash
python -m pytest
```

## Behavior Notes

- Energy is generated randomly for a fixed household (`House-101`).
- Marketplace trades are priced at `0.25` currency units per energy unit.
- `PaymentService` retries payment failures up to `RETRY_LIMIT` defined in `config.py`.
- Failed events are tracked by the broker's dead letter queue.

## Extending the Project

Possible enhancements:

- Add real configuration loading from a file or environment variables.
- Support multiple households and dynamic pricing.
- Add service registration and more event types.
- Improve test coverage for broker event routing and retry behavior.
