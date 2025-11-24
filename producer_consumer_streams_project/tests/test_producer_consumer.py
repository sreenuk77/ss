
from producer_consumer import run_producer_consumer

def test_run_producer_consumer_empty():
    assert run_producer_consumer([]) == []

def test_run_producer_consumer_simple():
    src = [1, 2, 3]
    dest = run_producer_consumer(src)
    assert dest == src
