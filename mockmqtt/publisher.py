"""
Simple MQTT Publisher for Robot Task Data

PURPOSE:
    Publishes robot task data to an MQTT broker every 5 seconds.
    Demonstrates basic MQTT publishing with minimal dependencies.

USAGE:
    python publisher.py
    
    Requires an MQTT broker running at 0.0.0.0:1883

FEATURES:
    - Publishes to robot/tasks topic every 5 seconds
    - Randomly selects robot names (roomba1, roomba2)
    - Randomly selects tasks (mopping/vacuuming rooms)
    - Includes ISO 8601 timestamps
    - Prints each published message to console

LIMITATIONS:
    - Not for production use (demo/testing only)
    - No connection retry logic
    - Hardcoded configuration (broker, topic, interval)
"""

import sys
import json
import random
import time
from datetime import datetime
import paho.mqtt.client as mqtt

# Configuration
BROKER_HOST = '0.0.0.0'
BROKER_PORT = 1883
TOPIC = 'zavarobots/roomba/task'
PUBLISH_INTERVAL = 5  # seconds

# Robot names to randomly select from
ROBOT_NAMES = ['roomba1', 'roomba2']

# Tasks to randomly select from
TASKS = [
    'mop living room',
    'vacuum bedroom 1',
    'vacuum bedroom 2',
    'mop kitchen',
    'vacuum hallway',
    'mop bathroom',
    'vacuum dining room',
    'vacuum office'
]

# Python version check
if sys.version_info < (3, 8):
    print("ERROR: Python 3.8 or higher is required")
    print(f"Current version: {sys.version}")
    sys.exit(1)


def on_connect(client, userdata, flags, rc):
    """Callback for when the client connects to the broker."""
    if rc == 0:
        print(f"Connected to MQTT broker at {BROKER_HOST}:{BROKER_PORT}")
        print(f"Publishing to topic: {TOPIC}")
        print(f"Publish interval: {PUBLISH_INTERVAL} seconds")
        print("-" * 60)
    else:
        print(f"ERROR: Failed to connect to MQTT broker. Return code: {rc}")
        sys.exit(1)


def on_publish(client, userdata, mid):
    """Callback for when a message is published."""
    pass


def generate_robot_data():
    """
    Generate random robot task data.
    
    Returns:
        dict: Robot data with robot name, task, and timestamp
    """
    return {
        'robot': random.choice(ROBOT_NAMES),
        'task': random.choice(TASKS),
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    }


def main():
    """Main function to publish robot task data."""
    print("Starting MQTT Publisher...")
    print(f"Target broker: {BROKER_HOST}:{BROKER_PORT}")
    
    # Create MQTT client
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_publish = on_publish
    
    # Connect to broker
    try:
        client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
    except Exception as e:
        print(f"ERROR: Could not connect to MQTT broker: {e}")
        print(f"Make sure an MQTT broker is running at {BROKER_HOST}:{BROKER_PORT}")
        sys.exit(1)
    
    # Start network loop in background
    client.loop_start()
    
    # Wait a moment for connection to establish
    time.sleep(1)
    
    try:
        # Publish data every PUBLISH_INTERVAL seconds
        while True:
            # Generate robot data
            data = generate_robot_data()
            
            # Convert to JSON string
            payload = json.dumps(data)
            
            # Publish to MQTT topic
            result = client.publish(TOPIC, payload)
            
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"Published: {payload}")
            else:
                print(f"ERROR: Failed to publish message. Return code: {result.rc}")
            
            # Wait before next publish
            time.sleep(PUBLISH_INTERVAL)
            
    except KeyboardInterrupt:
        print("\n" + "-" * 60)
        print("Shutting down publisher...")
    except Exception as e:
        print(f"\nERROR: {e}")
    finally:
        # Clean up
        client.loop_stop()
        client.disconnect()
        print("Disconnected from MQTT broker")


if __name__ == '__main__':
    main()
