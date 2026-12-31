import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, t, expected",
    [
        pytest.param("amor", "roma", True, id="example"),
        pytest.param("z", "z", True, id="singleton"),
        pytest.param("a", "b", False, id="different-letters"),
        pytest.param("aab", "abb", False, id="different-counts"),
        pytest.param("aa", "a", False, id="different-lengths"),
        pytest.param("banana", "nabana", True, id="repeated-letters"),
    ],
)
def test_valid_anagram(s, t, expected):
    assert Solution().isAnagram(s, t) is expected
