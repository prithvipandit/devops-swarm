import pytest
from utils import calculate_success_rate, process_data

def test_calculate_success_rate_normal():
    assert calculate_success_rate(5, 10) == 50.0
    assert calculate_success_rate(10, 10) == 100.0
    assert calculate_success_rate(0, 10) == 0.0

def test_calculate_success_rate_zero_attempts():
    # This test will fail until the bug is fixed.
    assert calculate_success_rate(0, 0) == 0.0
    assert calculate_success_rate(5, 0) == 0.0

def test_process_data():
    data = [
        {'successes': 8, 'total': 10},
        {'successes': 0, 'total': 0}, # This item triggers the zero division error
        {'successes': 5, 'total': 20}
    ]
    # We expect 0.0 for the item with 0 total
    expected = [80.0, 0.0, 25.0]
    assert process_data(data) == expected
