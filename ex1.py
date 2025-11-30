"""Service center request processing system using queue."""

import queue
import time
import uuid
from datetime import datetime


request_queue = queue.Queue()


def generate_request():
    """Create a new request and add it to the queue.

    Returns:
        dict: Request data with id, timestamp, and status.
    """
    # Generate a unique identifier for the request
    request_id = str(uuid.uuid4())[:8]
    request_data = {
        'id': request_id,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'status': 'new'
    }

    # Add the request to the queue
    request_queue.put(request_data)
    print(f"Request {request_id} created and added to the queue "
          f"at {request_data['timestamp']}")

    return request_data


def process_request():
    """Process a request from the queue.

    Returns:
        dict or None: Processed request data or None if queue is empty.
    """
    if not request_queue.empty():
        # Remove the request from the queue
        request = request_queue.get()
        print(f"Processing request {request['id']}...")

        # Simulate request processing
        time.sleep(0.5)

        print(f"Request {request['id']} processed successfully")
        print(f"Queue size: {request_queue.qsize()}")

        return request
    else:
        print("Queue is empty. No requests to process.")
        return None


def main():
    """Run the service center request processing system."""
    print("Service Center Request Processing System")
    print("Commands:")
    print("Enter - generate a new request")
    print("'g' + Enter - generate a new request")
    print("'p' + Enter - process a request")
    print("'q' + Enter - exit the program")
    print("'a' + Enter - automatic mode (generate + process)")

    try:
        while True:
            command = input(
                "Enter command (Enter/g/p/q/a): "
            ).strip().lower()

            if command == 'g':
                # Generate a new request
                generate_request()
                print(f"New request generated. "
                      f"Queue size: {request_queue.qsize()}")
            elif command == 'q':
                print("Exiting the program...")
                print(f"Remaining requests in queue: "
                      f"{request_queue.qsize()}")
                break
            elif command == 'p':
                process_request()
            elif command == 'a':
                # Automatic mode
                print("Automatic mode:")
                generate_request()
                time.sleep(0.5)
                process_request()
            elif command == '':
                generate_request()
            else:
                print("Unknown command. Please try again.")

    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
        print(f"Remaining requests in queue: {request_queue.qsize()}")

if __name__ == "__main__":
    main()