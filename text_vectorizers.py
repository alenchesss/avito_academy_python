import math
import re


class CountVectorizer:

    def __init__(self, lowercase=True, ngram_size=1):
        self._vocabulary = {}
        self.lowercase = lowercase
        self.ngram_size = ngram_size

    @property
    def vocabulary(self):
        return self._vocabulary

    @vocabulary.setter
    def vocabulary(self, value):
        indices = list(value.values())
        if sorted(indices) != list(range(len(indices))):
            raise ValueError('Некорректные индексы словаря')
        self._vocabulary = value.copy()

    @vocabulary.deleter
    def vocabulary(self):
        self._vocabulary = {}

    @classmethod
    def from_dict(cls, state):
        model = cls(
            lowercase=state.get('lowercase', True),
            ngram_size=state.get('ngram_size', 1)
        )
        model.vocabulary = state.get('vocabulary', {})
        return model

    def to_dict(self):
        return {
            'lowercase': self.lowercase,
            'ngram_size': self.ngram_size,
            'vocabulary': self.vocabulary.copy()
        }

    def add_word(self, word):
        if word not in self.vocabulary:
            self.vocabulary[word] = len(self.vocabulary)
        return self.vocabulary[word]

    def tokenize(self, text):
        if self.lowercase:
            text = text.lower()
        text = re.findall(r'\b\w+\b', text)
        tokens = []
        for i in range(len(text) - (self.ngram_size - 1)):
            tokens.append(' '.join(text[i:i + self.ngram_size]))
        return tokens

    def fit(self, corpus):
        words = []
        for text in corpus:
            words += self.tokenize(text)
        if len(words) == 0:
            raise ValueError()
        self.vocabulary = {}
        for word in words:
            self.add_word(word)
        return self

    def get_feature_names(self):
        return sorted(self.vocabulary, key=self.vocabulary.get)

    def transform(self, corpus):
        if not self.vocabulary:
            raise RuntimeError('Модель не обучена')
        matrix = []
        for text in corpus:
            row = [0] * len(self.vocabulary)
            for token in self.tokenize(text):
                if token in self.vocabulary:
                    row[self.vocabulary[token]] += 1
            matrix.append(row)
        return matrix

    def fit_transform(self, corpus):
        return self.fit(corpus).transform(corpus)

    def calculate_word_frequencies(self, corpus):
        frequencies = []
        matrix = self.fit_transform(corpus)
        words = self.get_feature_names()
        for i, word in enumerate(words):
            count = 0

            for row in matrix:
                count += row[i]

            frequencies.append({
                'word': word,
                'count': count
            })

        return frequencies


class TfidfVectorizer(CountVectorizer):

    def __init__(self, lowercase=True, use_idf=True):
        super().__init__(lowercase=lowercase)
        self.use_idf = use_idf
        self._idf = []

    @property
    def idf(self):
        return self._idf.copy()

    @classmethod
    def from_config(cls, config):
        model = cls(
            lowercase=config.get('lowercase', True),
            use_idf=config.get('use_idf', True)
        )
        return model

    def fit(self, corpus):
        super().fit(corpus)
        self._idf = []
        if self.use_idf:
            for word in self.get_feature_names():
                count = 0
                for text in corpus:
                    if word in self.tokenize(text):
                        count += 1
                value = math.log((len(corpus) + 1) / (count + 1)) + 1
                self._idf.append(value)
        return self

    def transform(self, corpus):
        matrix = super().transform(corpus)
        answer = []
        for row in matrix:
            total = sum(row)
            new_row = []
            for i, count in enumerate(row):
                if total == 0:
                    value = 0.0
                else:
                    value = count / total
                    if self.use_idf:
                        value *= self._idf[i]
                new_row.append(value)
            answer.append(new_row)
        return answer


class KeywordExtractor:

    def __init__(self, vectorizer, top_n=3):
        self.vectorizer = vectorizer
        self.top_n = top_n

    @property
    def top_n(self):
        return self._top_n

    @top_n.setter
    def top_n(self, value):
        if type(value) is not int or value <= 0:
            raise ValueError()
        self._top_n = value

    def fit(self, corpus):
        self.vectorizer.fit(corpus)
        return self

    def extract(self, corpus):
        matrix = self.vectorizer.transform(corpus)
        words = self.vectorizer.get_feature_names()
        tokens = []
        for row in matrix:
            result = []
            for i, weight in enumerate(row):
                if weight > 0:
                    result.append((words[i], weight))
            result.sort(key=lambda x: (-x[1], x[0]))
            tokens.append(result[:self.top_n])
        return tokens
