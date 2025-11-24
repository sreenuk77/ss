
from threading import Thread
from queue import Queue
import time
from typing import Any, Iterable, List

SENTINEL = object()

class Producer(Thread):
    def __init__(self, source: Iterable[Any], q: Queue, delay: float = 0.0):
        super().__init__()
        self.source = source
        self.q = q
        self.delay = delay

    def run(self):
        for item in self.source:
            if self.delay:
                time.sleep(self.delay)
            self.q.put(item)
            print(f"Producer: produced {item}")
        self.q.put(SENTINEL)
        print("Producer: sent sentinel and exiting")

class Consumer(Thread):
    def __init__(self, q: Queue, destination: List[Any], delay: float = 0.0):
        super().__init__()
        self.q = q
        self.destination = destination
        self.delay = delay

    def run(self):
        while True:
            item = self.q.get()
            if item is SENTINEL:
                self.q.put(SENTINEL)
                print("Consumer: received sentinel and exiting")
                break
            if self.delay:
                time.sleep(self.delay)
            print(f"Consumer: consumed {item}")
            self.destination.append(item)
            self.q.task_done()

def run_producer_consumer(source, delay_producer=0.0, delay_consumer=0.0):
    q = Queue()
    destination = []
    p = Producer(source, q, delay=delay_producer)
    c = Consumer(q, destination, delay=delay_consumer)
    c.start()
    p.start()
    p.join()
    q.join()
    c.join()
    return destination
