import pytest

from json_dict_processing import (
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
    create_processor,
)


@pytest.fixture
def config():
    return {
        'name': ['knownName', 'en'],
        'year': (['year'], int),
    }


@pytest.mark.parametrize('dictionary, keys, expected', [
    ({'id': '1'}, ['id'], '1'),
    ({'name': {'en': 'Alice'}}, ['name', 'en'], 'Alice'),
    ({'name': {}}, ['name', 'en'], None),
    ({}, ['name'], None),
    ({'name': None}, ['name', 'en'], None),
    ({'name': 'Alice'}, ['name', 'en'], None),
    ({'value': 0}, ['value'], 0),
    ({'id': '1'}, [], {'id': '1'}),
])
def test_extract_nested_value(dictionary, keys, expected):
    assert extract_nested_value(dictionary, keys) == expected


def test_process_dictionary_with_config(config):
    dictionary = {
        'knownName': {'en': 'Alice'},
        'year': '2000',
    }

    expected = {
        'name': 'Alice',
        'year': 2000,
    }

    assert process_dictionary_with_config(
        dictionary, config
    ) == expected


def test_process_dictionary_missing_values(config):
    dictionary = {'knownName': {'en': 'Alice'}}

    expected = {
        'name': 'Alice',
        'year': None,
    }

    assert process_dictionary_with_config(
        dictionary, config
    ) == expected


def test_process_dictionary_empty(config):
    assert process_dictionary_with_config({}, config) == {
        'name': None,
        'year': None,
    }


def test_process_dictionary_empty_config():
    assert process_dictionary_with_config({'id': '1'}, {}) == {}


def test_process_list_of_dicts(config):
    dataset = [
        {'knownName': {'en': 'Alice'}, 'year': '2000'},
        {'knownName': {'en': 'Bob'}, 'year': '2010'},
    ]

    expected = [
        {'name': 'Alice', 'year': 2000},
        {'name': 'Bob', 'year': 2010},
    ]

    assert process_list_of_dicts_with_config(
        dataset, config
    ) == expected


def test_process_list_of_dicts_empty(config):
    assert process_list_of_dicts_with_config([], config) == []


def test_create_dictionary_processor(config):
    processor = create_processor(config)

    dictionary = {
        'knownName': {'en': 'Alice'},
        'year': '2000',
    }

    assert processor(dictionary) == {
        'name': 'Alice',
        'year': 2000,
    }


def test_create_list_processor(config):
    processor = create_processor(config, list_processor=True)

    dataset = [
        {'knownName': {'en': 'Alice'}, 'year': '2000'},
        {'knownName': {'en': 'Bob'}},
    ]

    expected = [
        {'name': 'Alice', 'year': 2000},
        {'name': 'Bob', 'year': None},
    ]

    assert processor(dataset) == expected
