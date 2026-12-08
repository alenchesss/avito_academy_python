def add_attribute(dataset, attribute, calculation):
    """Добавляет вычисляемый атрибут в каждый словарь датасета"""
    calculated_dataset = []
    for dictionary in dataset:
        calculated_dict = dictionary.copy()
        calculated_dict[attribute] = calculation(calculated_dict)
        calculated_dataset.append(calculated_dict)
    return calculated_dataset
