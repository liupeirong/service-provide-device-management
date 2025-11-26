"""
Simple Timeseries REST API Server

PURPOSE:
    Provides a minimal HTTP server that returns randomly generated timeseries
    data for testing and demonstration purposes. Shows how to create a REST API
    using only Python standard library - no frameworks required.

USAGE:
    python server.py
    
    Then access: http://localhost:8000/data

FEATURES:
    - Single GET endpoint at /data
    - Returns 10 random timeseries data points per request
    - Alternating temperature and battery sensor readings
    - ISO 8601 timestamps
    - Zero external dependencies

LIMITATIONS:
    - Not for production use (demo/testing only)
    - No authentication or SSL
    - Single-threaded (concurrent requests may behave unexpectedly)
    - Hardcoded configuration (PORT, value ranges)
"""

import sys
import json
import random
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

# Configuration
# LIMITATION: Port is hardcoded. Change here if 8000 is in use.
PORT = 8080
HOST = '0.0.0.0'

# Python version check
if sys.version_info < (3, 8):
    print("ERROR: Python 3.8 or higher is required")
    print(f"Current version: {sys.version}")
    sys.exit(1)


def generate_value(sensor_name):
    """
    Generate a random sensor value based on sensor type.
    
    Args:
        sensor_name (str): Either "temperature" or "battery"
    
    Returns:
        float: Random value rounded to 2 decimal places
            - Temperature: 15.0 to 35.0 (degrees Celsius)
            - Battery: 0.0 to 100.0 (percentage)
    """
    if sensor_name == "temperature":
        # Temperature range: 15-35°C (realistic room/outdoor temp)
        return round(random.uniform(15.0, 35.0), 2)
    else:  # battery
        # Battery range: 0-100% (standard percentage)
        return round(random.uniform(0.0, 100.0), 2)


def generate_timeseries_data():
    """
    Generate an array of 10 timeseries data points.
    
    Returns:
        list: Array of 10 dictionaries, each containing:
            - name (str): "temperature" or "battery"
            - value (float): Random sensor reading
            - timestamp (str): ISO 8601 formatted current time
    
    Data Structure:
        Each dictionary has 3 fields:
        - name: Sensor type identifier
        - value: Randomly generated measurement
        - timestamp: Current time when data point was created
    
    Pattern:
        Sensor names alternate between temperature and battery:
        - Even indices (0,2,4,6,8): temperature
        - Odd indices (1,3,5,7,9): battery
        This ensures an even distribution of both sensor types.
    """
    data = []
    
    # Generate exactly 10 data points (per FR-003)
    for i in range(10):
        # Alternating pattern: temperature on even indices, battery on odd
        # This ensures 5 temperature + 5 battery readings
        sensor_name = "temperature" if i % 2 == 0 else "battery"
        
        # Create data point with all required fields (per FR-004)
        data_point = {
            "name": sensor_name,                          # FR-005: temperature or battery
            "value": generate_value(sensor_name),         # FR-006: random value
            "timestamp": datetime.now().isoformat()       # FR-007: current time, ISO 8601
        }
        
        data.append(data_point)
    
    return data


def generate_navigation_data():
    """
    Generate an array of 10 navigation data points.
    
    Returns:
        list: Array of 10 dictionaries, each containing:
            - timestamp (str): ISO 8601 formatted current time
            - latitude: float
            - longitude: float
    
    Data Structure:
        Each dictionary has 3 fields:
        - latitude: randomly generated GPS measure
        - longitude: Randomly generated GPS measurement
        - timestamp: Current time when data point was created
    
    Pattern:
        Data points represent GPS coordinates:
        - Each point has latitude and longitude
        - Latitude ranges from -90 to 90
        - Longitude ranges from -180 to 180
    """
    data = []
    
    # Generate exactly 10 data points (per FR-003)
    for i in range(10):
        # Generate random latitude and longitude within valid ranges
        latitude = round(random.uniform(-90.0, 90.0), 6)
        longitude = round(random.uniform(-180.0, 180.0), 6)

        # Create data point with all required fields (per FR-004)
        data_point = {
            "latitude": latitude,
            "longitude": longitude,
            "timestamp": datetime.now().isoformat()
        }

        data.append(data_point)

    return data
        

class DataRequestHandler(BaseHTTPRequestHandler):
    """
    HTTP request handler for the timeseries API.
    
    Handles GET requests to /data endpoint and returns JSON timeseries data.
    """
    
    def log_message(self, format, *args):
        """Override to suppress default request logging (keep output clean)."""
        pass
    
    def do_GET(self):
        """
        Handle GET requests.
        
        Routes:
            /data - Returns JSON array of 10 timeseries data points
            other - Returns 404 Not Found
        """
        if self.path == '/sensor':
            # Generate fresh data for this request (FR-014: different values each call)
            data = generate_timeseries_data()
            
            # Serialize to JSON (FR-008: return in JSON format)
            response_body = json.dumps(data)
            
            # Set response status and headers (FR-008: appropriate Content-Type)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.end_headers()
            
            # Send response body
            self.wfile.write(response_body.encode('utf-8'))

        elif self.path == '/nav':
            # Generate fresh data for this request (FR-014: different values each call)
            data = generate_navigation_data()
            
            # Serialize to JSON (FR-008: return in JSON format)
            response_body = json.dumps(data)
            
            # Set response status and headers (FR-008: appropriate Content-Type)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response_body)))
            self.end_headers()
            
            # Send response body
            self.wfile.write(response_body.encode('utf-8'))
            
        else:
            # Unknown path - return 404
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'404 Not Found\nEndpoint /data is available')


def main():
    """
    Start the HTTP server and listen for requests.
    
    The server runs until interrupted with Ctrl+C.
    """
    try:
        # Create HTTP server (FR-001: accessible at http://localhost:8000)
        # LIMITATION: Single-threaded server (not suitable for production)
        server = HTTPServer((HOST, PORT), DataRequestHandler)
        
        # Print startup message (FR-013: output showing server URL)
        print(f"Server running at http://{HOST}:{PORT}")
        print("Press Ctrl+C to stop")
        
        # Start serving requests (blocks until interrupted)
        server.serve_forever()
        
    except KeyboardInterrupt:
        # Graceful shutdown on Ctrl+C
        print("\nKeyboard interrupt received, shutting down server")
        server.shutdown()
        
    except OSError as e:
        # Handle port already in use error
        if 'Address already in use' in str(e) or 'WinError 10048' in str(e):
            print(f"ERROR: Port {PORT} is already in use")
            print(f"Solution: Stop the other service using port {PORT}, or")
            print(f"          Change PORT constant in this file to a different port (e.g., 8080)")
            sys.exit(1)
        else:
            # Re-raise other OS errors
            raise


if __name__ == '__main__':
    # FR-009: Runnable with single command (python server.py)
    main()
