from statistics import mean, median


def calculate_mean(values):
    """Находит среднее списка значений"""
    return mean(values)


def calculate_median(values):
    """Находит медиану списка значений"""
    return median(values)


def calculate_max(values):
    """Находит максимум списка значений"""
    return max(values)


def calculate_count(values):
    """Находит количество элементов списка значений"""
    return len(values)


def get_top_n(dataset, attribute, n):
    """Возвращает топ-N записей по заданному атрибуту"""
    top_dataset = []
    for dictionary in dataset:
        if attribute in dictionary and dictionary[attribute] is not None:
            top_dataset.append(dictionary)
    top_dataset = sorted(top_dataset,
                         key=lambda dictionary: dictionary[attribute],
                         reverse=True)[:n]
    return top_dataset
