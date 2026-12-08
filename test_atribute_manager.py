from atribute_manager import add_attribute


def test_add_attribute():
    dataset = [
        {'birth_year': 1950},
        {'birth_year': 1960},
    ]

    expected = [
        {'birth_year': 1950, 'age': 50},
        {'birth_year': 1960, 'age': 40},
    ]

    result = add_attribute(
        dataset, 'age',
        lambda dictionary: 2000 - dictionary['birth_year']
    )

    assert result == expected


def test_add_attribute_original_dataset():
    dataset = [{'age': 30}]

    add_attribute(
        dataset, 'double_age',
        lambda dictionary: dictionary['age'] * 2
    )

    assert dataset == [{'age': 30}]


def test_add_attribute_empty_dataset():
    assert add_attribute([], 'age', lambda dictionary: 30) == []


def test_add_attribute_existing():
    dataset = [{'age': 30}]

    result = add_attribute(
        dataset, 'age',
        lambda dictionary: dictionary['age'] + 1
    )

    assert result == [{'age': 31}]
