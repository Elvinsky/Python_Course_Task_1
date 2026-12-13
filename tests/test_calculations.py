import pytest

from domain.calculations import total


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        ([], 0),
        ([5], 5),
        ([2, 3, 4], 9),
    ],
)
def test_total(prices: list[int], expected: int) -> None:
    assert total(prices) == expected
