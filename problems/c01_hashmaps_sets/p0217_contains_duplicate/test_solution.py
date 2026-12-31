import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([7, 2, 4, 7], True, id="example"),
        pytest.param([6], False, id="singleton"),
        pytest.param([2, 1, 0, -1], False, id="distinct"),
        pytest.param([-4, -4, -4], True, id="all-equal"),
        pytest.param([0, 1, 0, 1], True, id="multiple-repeats"),
        pytest.param([-(10**9), 10**9], False, id="bounds"),
    ],
)
def test_contains_duplicate(nums, expected):
    assert Solution().containsDuplicate(nums) is expected
