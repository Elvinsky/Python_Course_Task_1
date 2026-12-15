import pytest

from domain.sum import sum_two_numbers


@pytest.mark.parametrize(
	("a", "b", "expected"),
	[(1, 24, 25), (0, 0, 0), (11, -1, 10)],
)
def test_add(a: int, b: int, expected: int) -> None:
	assert sum_two_numbers(a, b) == expected
