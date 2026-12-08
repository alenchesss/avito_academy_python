import pytest

from dataset_helpers import (
    count_missing_values,
    calculate_missing_ratio,
    filter_dataset,
    group_by_attributes,
    apply_aggregation,
)
from aggregations import calculate_mean


@pytest.fixture
def dataset():
    return [
        {'country': 'USA', 'age': 20},
        {'country': 'UK', 'age': 30},
        {'country': 'USA', 'age': None},
    ]


def test_count_missing_values(dataset):
    assert count_missing_values(dataset) == {
        'country': 0,
        'age': 1,
    }


def test_count_missing_values_empty():
    assert count_missing_values([]) == {}


def test_count_missing_values_no_missing():
    assert count_missing_values([{'age': 20}]) == {'age': 0}


def test_calculate_missing_ratio(dataset):
    assert calculate_missing_ratio(dataset) == pytest.approx({
        'country': 0,
        'age': 1 / 3,
    })


def test_calculate_missing_ratio_empty():
    assert calculate_missing_ratio([]) == {}


def test_calculate_missing_ratio_different_attributes():
    dataset = [
        {'age': None},
        {'country': 'USA'},
    ]

    assert calculate_missing_ratio(dataset) == {
        'age': 1.0,
        'country': 0.0,
    }


def test_filter_dataset(dataset):
    result = filter_dataset(
        dataset,
        lambda dictionary: dictionary['country'] == 'USA'
    )

    assert result == [dataset[0], dataset[2]]


def test_filter_dataset_no_matches(dataset):
    result = filter_dataset(
        dataset,
        lambda dictionary: dictionary['country'] == 'France'
    )

    assert result == []


def test_filter_dataset_empty():
    assert filter_dataset([], lambda dictionary: True) == []


def test_group_by_attributes(dataset):
    expected = {
        ('USA',): [dataset[0], dataset[2]],
        ('UK',): [dataset[1]],
    }

    assert group_by_attributes(dataset, ['country']) == expected


def test_group_by_multiple_attributes(dataset):
    expected = {
        ('USA', 20): [dataset[0]],
        ('UK', 30): [dataset[1]],
        ('USA', None): [dataset[2]],
    }

    assert group_by_attributes(
        dataset, ['country', 'age']
    ) == expected


def test_group_by_attributes_empty():
    assert group_by_attributes([], ['country']) == {}


def test_apply_aggregation(dataset):
    assert apply_aggregation(
        dataset, 'age', calculate_mean
    ) == 25


def test_apply_aggregation_missing_attribute():
    dataset = [{'age': 20}, {}, {'age': 40}]

    assert apply_aggregation(
        dataset, 'age', calculate_mean
    ) == 30


def test_apply_aggregation_all_missing():
    dataset = [{'age': None}, {'age': None}]

    assert apply_aggregation(
        dataset, 'age', calculate_mean
    ) is None


def test_apply_aggregation_empty():
    assert apply_aggregation([], 'age', calculate_mean) is None
