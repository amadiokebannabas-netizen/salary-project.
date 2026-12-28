from salary import calculate_bonus
def test_bonus_for_100000():
    assert calculate_bonus(100000) == 10000

def test_bonus_for_200000():
    assert calculate_bonus(200000) == 20000

def test_bonus_for_500000():
        assert calculate_bonus(50000) == 5000

