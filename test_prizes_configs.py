from prizes_configs import prize_processor


def test_prize_processor():
    prizes = [
        {
            'prizeAmount': 10000000,
            'prizeAmountAdjusted': 15000000,
            'awardYear': '2000',
            'category': {'en': 'Physics'},
            'prizeStatus': 'received',
            'motivation': {'en': 'for their discovery'},
        },
    ]

    expected = [
        {
            'prize_amount': 10000000,
            'prize_amount_adjusted': 15000000,
            'award_year': 2000,
            'category_en': 'Physics',
            'prize_status': 'received',
            'motivation': 'for their discovery',
        },
    ]

    processor = prize_processor()

    assert processor(prizes) == expected


def test_prize_processor_missing_values():
    processor = prize_processor()

    assert processor([{}]) == [
        {
            'prize_amount': None,
            'prize_amount_adjusted': None,
            'award_year': None,
            'category_en': None,
            'prize_status': None,
            'motivation': None,
        },
    ]


def test_prize_processor_multiple_prizes():
    prizes = [
        {'awardYear': '1903', 'category': {'en': 'Physics'}},
        {'awardYear': '1911', 'category': {'en': 'Chemistry'}},
    ]

    processor = prize_processor()
    result = processor(prizes)

    assert len(result) == 2
    assert result[0]['award_year'] == 1903
    assert result[0]['category_en'] == 'Physics'
    assert result[1]['award_year'] == 1911
    assert result[1]['category_en'] == 'Chemistry'


def test_prize_processor_empty():
    processor = prize_processor()

    assert processor([]) == []
