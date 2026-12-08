import pytest

from text_vectorizers import (
    CountVectorizer,
    TfidfVectorizer,
    KeywordExtractor,
)


@pytest.fixture
def corpus():
    return ['cat cat sleeps', 'cat eats']


@pytest.mark.parametrize('text, expected', [
    ('Cat, CAT!', ['cat', 'cat']),
    ('A cat.', ['a', 'cat']),
    ('', []),
])
def test_tokenize(text, expected):
    vectorizer = CountVectorizer()
    assert vectorizer.tokenize(text) == expected


def test_fit_transform(corpus):
    vectorizer = CountVectorizer()

    assert vectorizer.fit_transform(corpus) == [
        [2, 1, 0],
        [1, 0, 1],
    ]

    assert vectorizer.get_feature_names() == [
        'cat', 'sleeps', 'eats'
    ]


def test_calculate_word_frequencies(corpus):
    vectorizer = CountVectorizer()

    expected = [
        {'word': 'cat', 'count': 3},
        {'word': 'sleeps', 'count': 1},
        {'word': 'eats', 'count': 1},
    ]

    assert vectorizer.calculate_word_frequencies(
        corpus
    ) == expected


def test_transform_unknown_words(corpus):
    vectorizer = CountVectorizer()
    vectorizer.fit(corpus)

    assert vectorizer.transform(['dog']) == [[0, 0, 0]]


def test_transform_without_fit():
    vectorizer = CountVectorizer()

    with pytest.raises(RuntimeError):
        vectorizer.transform(['cat'])


@pytest.mark.parametrize('empty_corpus', [
    [],
    [''],
])
def test_fit_empty_corpus(empty_corpus):
    vectorizer = CountVectorizer()

    with pytest.raises(ValueError):
        vectorizer.fit(empty_corpus)


def test_tfidf(corpus):
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(corpus)

    assert vectorizer.idf == pytest.approx([
        1.0, 1.405465, 1.405465
    ])

    assert matrix[0] == pytest.approx([
        2 / 3, 1.405465 / 3, 0
    ])

    assert matrix[1] == pytest.approx([
        0.5, 0, 1.405465 / 2
    ])


def test_tfidf_without_idf(corpus):
    vectorizer = TfidfVectorizer(use_idf=False)
    matrix = vectorizer.fit_transform(corpus)

    assert matrix[0] == pytest.approx([2 / 3, 1 / 3, 0])
    assert matrix[1] == pytest.approx([0.5, 0, 0.5])
    assert vectorizer.transform(['dog']) == [[0, 0, 0]]


def test_keyword_extractor():
    extractor = KeywordExtractor(
        CountVectorizer(), top_n=2
    )

    corpus = ['cat cat sleeps eats']
    extractor.fit(corpus)

    assert extractor.extract(corpus) == [
        [('cat', 2), ('eats', 1)]
    ]

    assert extractor.extract(['dog']) == [[]]


def test_keyword_extractor_tfidf(corpus):
    extractor = KeywordExtractor(
        TfidfVectorizer(), top_n=1
    )

    extractor.fit(corpus)
    result = extractor.extract(corpus)

    assert result[0][0][0] == 'cat'
    assert result[0][0][1] == pytest.approx(2 / 3)

    assert result[1][0][0] == 'eats'
    assert result[1][0][1] == pytest.approx(1.405465 / 2)


@pytest.mark.parametrize('top_n', [0, -1, 1.5])
def test_keyword_extractor_invalid_top_n(top_n):
    with pytest.raises(ValueError):
        KeywordExtractor(CountVectorizer(), top_n=top_n)
