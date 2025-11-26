# Mock MQTT Publisher

Simple Python app that publishes robot task data to an MQTT broker every 5 seconds.

## Requirements

- Python 3.8 or higher
- MQTT broker running at `0.0.0.0:1883`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python publisher.py
```

The publisher will connect to the MQTT broker and start publishing messages to the `robot/tasks` topic every 5 seconds.

## Data Format

Each published message is a JSON object with the following structure:

```json
{"robot": "roomba1", "task": "mop living room", "timestamp": "2025-11-23T10:30:45.123456Z"}
```

- `robot`: Either "roomba1" or "roomba2" (randomly selected)
- `task`: A simple cleaning task (randomly selected from predefined list)
- `timestamp`: ISO 8601 formatted UTC timestamp

## Example Output

```
Starting MQTT Publisher...
Target broker: 0.0.0.0:1883
Connected to MQTT broker at 0.0.0.0:1883
Publishing to topic: robot/tasks
Publish interval: 5 seconds
------------------------------------------------------------
Published: {"robot": "roomba2", "task": "vacuum bedroom 1", "timestamp": "2025-11-23T10:30:45.123456Z"}
Published: {"robot": "roomba1", "task": "mop kitchen", "timestamp": "2025-11-23T10:30:50.234567Z"}
...
```

## Testing with Mosquitto

To test this publisher, you can use Mosquitto MQTT broker and client:

1. Start Mosquitto broker:
   ```bash
   mosquitto -p 1883
   ```

2. Subscribe to the topic (in another terminal):
   ```bash
   mosquitto_sub -h 0.0.0.0 -p 1883 -t robot/tasks
   ```

3. Run the publisher:
   ```bash
   python publisher.py
   ```

## Stopping the Publisher

Press `Ctrl+C` to stop the publisher gracefully.
