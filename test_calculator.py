import pytest
from calculator import Calculator, StopError

@pytest.fixture
def calc():
    return Calculator()

@pytest.mark.parametrize(
    "operation, x, y, expected",
    [
        pytest.param("+", 5, 3, 8, id="plus_ints"),
        pytest.param("add", 15.5, 2.5, 18.0, id="add_floats"),
        pytest.param("-", 10, 15, -5, id="minus_ints"),
        pytest.param("subtract", 100, 25, 75, id="subtract_ints"),
        pytest.param("*", 2.5, 4, 10.0, id="mul_floats"),
        pytest.param("multiply", 7, 6, 42, id="multiply_ints"),
        pytest.param("/", 15, 3, 5.0, id="div_ints"),
        pytest.param("divide", 10, 4, 2.5, id="divide_floats"),
        pytest.param("**", 2, 8, 256, id="power_ints"),
        pytest.param("pow", 3, 4, 81, id="pow_ints"),
        pytest.param("sqrt", 16, None, 4.0, id="sqrt_int"),
        pytest.param("** 0.5", 9, None, 3.0, id="power_0.5"),
    ]
)

def test_operations(calc, operation, x, y, expected):
    assert calc.math_operation(operation, x, y) == expected

@pytest.mark.parametrize(
    "operation, x, y, expected_msg",
    [
        pytest.param("/", 5, 0, "Нельзя делить на 0", id="div_by_zero_slash"),
        pytest.param("div", 10, 0, "Нельзя делить на 0", id="div_by_zero_word"),
        pytest.param("sqrt", -4, None, "Нельзя извлечь корень из отрицательного числа", id="sqrt_negative_word"),
        pytest.param("** 0.5", -9, None, "Нельзя извлечь корень из отрицательного числа", id="sqrt_negative_symbol"),
    ]
)

def test_operations_errors(calc, operation, x, y, expected_msg):
    with pytest.raises(StopError, match=expected_msg):
        calc.math_operation(operation, x, y)

def test_history(calc):
    calc.math_operation("+", 2, 3)
    calc.math_operation("sqrt", 9)
    
    assert len(calc.history_list) == 2
    assert calc.history_list[0] == "+ 2.0 3.0 = 5.0"
    assert calc.history_list[1] == "sqrt(9.0) = 3.0"
