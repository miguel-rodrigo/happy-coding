import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        pytest.param([8, 1, 6, 4], 10, [2, 3], id="example"),
        pytest.param([3, 3], 6, [0, 1], id="equal-values"),
        pytest.param([5, 1, 9], 10, [1, 2], id="distinct-indices"),
        pytest.param([-7, -2, 4, -5], -12, [0, 3], id="negative-target"),
        pytest.param([0, 8, 2, 0], 0, [0, 3], id="two-zeros"),
        pytest.param([10**9, 3, -(10**9)], 0, [0, 2], id="bounds"),
    ],
)
def test_two_sum(nums, target, expected):
    assert sorted(Solution().twoSum(nums, target)) == expected
