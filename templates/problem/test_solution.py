import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "value, expected",
    [
        pytest.param(1, 1, id="example"),
    ],
)
def test_method(value, expected):
    assert Solution().method(value) == expected
