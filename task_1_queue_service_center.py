# task_1_queue_service_center.py
from queue import Queue
from dataclasses import dataclass
from datetime import datetime
import itertools
import random
import time


@dataclass(frozen=True)
class Request:
    request_id: int
    created_at: str
    topic: str


REQUEST_TOPICS = [
    "Password reset",
    "Account lock",
    "Bug report",
    "Payment issue",
    "Access request",
    "Other",
]


def generate_request(q: Queue, counter: itertools.count) -> Request:
    """Create a new request and add it to the queue."""
    req = Request(
        request_id=next(counter),
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        topic=random.choice(REQUEST_TOPICS),
    )
    q.put(req)
    print(f"[NEW] Added request #{req.request_id} ({req.topic}) at {req.created_at}")
    return req


def process_request(q: Queue) -> None:
    """Process one request from the queue if available."""
    if not q.empty():
        req: Request = q.get()
        print(f"[PROCESS] Handling request #{req.request_id} ({req.topic})...")
        # Imitation of work
        time.sleep(0.2)
        print(f"[DONE] Request #{req.request_id} processed.\n")
        q.task_done()
    else:
        print("[INFO] Queue is empty. Nothing to process.\n")


def main() -> None:
    q = Queue()
    counter = itertools.count(1)

    print("Service Center Simulation (Queue)")
    print("Commands: [Enter] step, g - generate only, p - process only, q - quit\n")

    while True:
        cmd = input(">> ").strip().lower()

        if cmd == "q":
            print("Exit.")
            break
        elif cmd == "g":
            generate_request(q, counter)
        elif cmd == "p":
            process_request(q)
        else:
            # default step: generate 0-2 new requests, then process 1
            for _ in range(random.randint(0, 2)):
                generate_request(q, counter)
            process_request(q)


if __name__ == "__main__":
    main()
