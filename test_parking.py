
from parking import fee

def test_two_wheeler():
    assert fee("two", 3) == 60

def test_four_wheeler():
    assert fee("four", 3) == 150

def test_heavy_vehicle():
    assert fee("heavy", 3) == 300

def test_invalid_vehicle():
    assert fee("car", 3) == 0
