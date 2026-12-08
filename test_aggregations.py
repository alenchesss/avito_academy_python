from statistics import StatisticsError

import pytest

from aggregations import (
    calculate_mean,
    calculate_median,
    calculate_max,
    calculate_count,
    get_top_n,
)


@pytest.mark.parametrize('values, expected', [
    ([2, 4, 6], 4),
    ([1, 2], 1.5),
    ([5], 5),
    ([-4, -2, 0], -2),
])
def test_calculate_mean(values, expected):
    assert calculate_mean(values) == pytest.approx(expected)


@pytest.mark.parametrize('values, expected', [
    ([3, 1, 2], 2),
    ([4, 1, 3, 2], 2.5),
    ([7], 7),
])
def test_calculate_median(values, expected):
    assert calculate_median(values) == expected


@pytest.mark.parametrize('values, expected', [
    ([1, 5, 3], 5),
    ([-5, -2, -8], -2),
    ([7], 7),
])
def test_calculate_max(values, expected):
    assert calculate_max(values) == expected


@pytest.mark.parametrize('values, expected', [
    ([1, 2, 3], 3),
    ([], 0),
    ([5], 1),
])
def test_calculate_count(values, expected):
    assert calculate_count(values) == expected


def test_get_top_n():
    dataset = [
        {'age': 30},
        {'age': 50},
        {'age': 40},
        {'age': None},
        {},
    ]

    expected = [
        {'age': 50},
        {'age': 40},
    ]

    assert get_top_n(dataset, 'age', 2) == expected


def test_get_top_n_empty():
    assert get_top_n([], 'age', 2) == []


def test_get_top_n_large_n():
    dataset = [{'age': 30}]
    assert get_top_n(dataset, 'age', 5) == dataset


@pytest.mark.parametrize('aggregation, error', [
    (calculate_mean, StatisticsError),
    (calculate_median, StatisticsError),
    (calculate_max, ValueError),
])
def test_empty_values(aggregation, error):
    with pytest.raises(error):
        aggregation([])


def test_get_top_n_zero():
    dataset = [{'age': 30}]
    assert get_top_n(dataset, 'age', 0) == []
