from utils import distance, wrap_angle
import math

def test_distance():
    assert distance((0, 0), (3, 4)) == 5.0

def test_wrap_angle():
    assert wrap_angle(3 * math.pi) == math.pi
