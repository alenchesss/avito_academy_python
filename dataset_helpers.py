def count_missing_values(dataset):
    """Подсчитывает количество пропущенных значений для каждого атрибута"""
    missing_values = {}
    for dictionary in dataset:
        for key, value in dictionary.items():
            if key not in missing_values:
                missing_values[key] = 0
            if value is None:
                missing_values[key] += 1
    return missing_values


def calculate_missing_ratio(dataset):
    """Подсчитывает долю пропущенных значений для каждого атрибута"""
    ratio = {}
    count_missing = count_missing_values(dataset)
    count_total = {}
    for dictionary in dataset:
        for key in dictionary.keys():
            count_total[key] = count_total.get(key, 0) + 1
    for element, count in count_missing.items():
        ratio[element] = count / count_total[element]
    return ratio


def filter_dataset(dataset, condition):
    """Фильтрует список словарей по заданному условию"""
    filtered_dataset = []
    for dictionary in dataset:
        if condition(dictionary):
            filtered_dataset.append(dictionary)
    return filtered_dataset


def group_by_attributes(dataset, attributes):
    """Группирует данные по заданным атрибутам"""
    grouped_dataset = {}
    for dictionary in dataset:
        key_group = tuple(dictionary[attribute] for attribute in attributes)
        if key_group not in grouped_dataset:
            grouped_dataset[key_group] = []
        grouped_dataset[key_group].append(dictionary)
    return grouped_dataset


def apply_aggregation(dataset, attribute, aggregation):
    """Применяет функцию агрегации к списку словарей"""
    values_dataset = []
    for dictionary in dataset:
        if attribute in dictionary and dictionary[attribute] is not None:
            values_dataset.append(dictionary[attribute])
    if not values_dataset:
        return None
    return aggregation(values_dataset)
