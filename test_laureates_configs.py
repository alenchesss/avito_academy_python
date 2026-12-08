import pytest

from laureates_configs import (
    process_year,
    person_processor,
    org_processor,
)


@pytest.mark.parametrize('date, expected', [
    ('1943-01-01', 1943),
    ('2000-12-31', 2000),
    ('1901-00-00', 1901),
    ('1990', 1990),
])
def test_process_year(date, expected):
    assert process_year(date) == expected


def test_process_year_invalid():
    with pytest.raises(ValueError):
        process_year('unknown')


def test_person_processor():
    person = {
        'id': '1',
        'knownName': {'en': 'Alice'},
        'gender': 'female',
        'birth': {
            'date': '1950-05-10',
            'place': {
                'country': {'en': 'USA'},
                'countryNow': {'en': 'USA'},
            },
        },
        'nobelPrizes': [
            {
                'awardYear': '2000',
                'category': {'en': 'Physics'},
            },
        ],
    }

    expected = {
        'id': '1',
        'name': 'Alice',
        'gender': 'female',
        'birth_year': 1950,
        'country_birth': 'USA',
        'country_now': 'USA',
        'prizes_relevant': [
            {
                'prize_amount': None,
                'prize_amount_adjusted': None,
                'award_year': 2000,
                'category_en': 'Physics',
                'prize_status': None,
                'motivation': None,
            },
        ],
    }

    processor = person_processor()

    assert processor(person) == expected


def test_person_processor_missing_values():
    processor = person_processor()

    assert processor({'id': '1'}) == {
        'id': '1',
        'name': None,
        'gender': None,
        'birth_year': None,
        'country_birth': None,
        'country_now': None,
        'prizes_relevant': None,
    }


def test_org_processor():
    organization = {
        'id': '2',
        'orgName': {'en': 'Organization'},
        'founded': {
            'date': '1950-01-01',
            'place': {
                'country': {'en': 'Switzerland'},
                'countryNow': {'en': 'Switzerland'},
            },
        },
        'nobelPrizes': [
            {
                'awardYear': '2000',
                'category': {'en': 'Peace'},
            },
        ],
    }

    expected = {
        'id': '2',
        'name': 'Organization',
        'founded_year': 1950,
        'country_founded': 'Switzerland',
        'country_now': 'Switzerland',
        'prizes_relevant': [
            {
                'prize_amount': None,
                'prize_amount_adjusted': None,
                'award_year': 2000,
                'category_en': 'Peace',
                'prize_status': None,
                'motivation': None,
            },
        ],
    }

    processor = org_processor()

    assert processor(organization) == expected


def test_org_processor_missing_values():
    processor = org_processor()

    assert processor({'id': '2'}) == {
        'id': '2',
        'name': None,
        'founded_year': None,
        'country_founded': None,
        'country_now': None,
        'prizes_relevant': None,
    }
