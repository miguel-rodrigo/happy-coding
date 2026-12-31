import pytest

from .solution import Solution


def normalize(groups):
    return sorted(sorted(group) for group in groups)


@pytest.mark.parametrize(
    "strs, expected",
    [
        pytest.param(["sol", "luz", "los"], [["sol", "los"], ["luz"]], id="example"),
        pytest.param([""], [[""]], id="empty-string"),
        pytest.param(["", "a", ""], [["", ""], ["a"]], id="repeated-empty"),
        pytest.param(["ab", "ba", "ab"], [["ab", "ab", "ba"]], id="duplicates"),
        pytest.param(["aab", "abb", "baa"], [["aab", "baa"], ["abb"]], id="counts"),
        pytest.param(["z", "a", "az"], [["z"], ["a"], ["az"]], id="distinct"),
    ],
)
def test_group_anagrams(strs, expected):
    assert normalize(Solution().groupAnagrams(strs)) == normalize(expected)
