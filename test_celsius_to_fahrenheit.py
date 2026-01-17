from celsius_to_fahrenheit import celsius_to_fahrenheit

def test_positive_temp():
    assert celsius_to_fahrenheit(0) == 32

def test_normal_temp():
    assert celsius_to_fahrenheit(25) == 77

def test_high_temp():
    assert celsius_to_fahrenheit(100) == 212

def test_low_temp():
    assert celsius_to_fahrenheit(-40) == -40