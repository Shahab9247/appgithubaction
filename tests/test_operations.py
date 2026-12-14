from src.math_operations import add,sub

def test_add():
    assert add(1,2) == 3
    assert add(3,4) == 5
    assert add(-1,1)==0

def test_sub():
    assert sub(5,2) == 3
    assert sub(9,4) == 5
    assert sub(-5,2) == -7
    assert sub(2,3) == -1