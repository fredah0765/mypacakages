from mypackages import myPython

def test_top_n():
    assert myPython.top_n([3, 1, 4, 1, 5], 3) == [5, 4, 3], 'incorrect'
    assert myPython.top_n([1, 2, 3, 4, 5], 2) == [5, 4], 'incorrect'
    assert myPython.top_n([5, 4, 3, 2, 1], 5) == [5, 4, 3, 2, 1], 'incorrect'