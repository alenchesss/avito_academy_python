def extract_nested_value(obj, keys):
    """Извлекает значение по цепочке ключей из вложенного словаря"""
    for key in keys:
        if isinstance(obj, dict) and key in obj:
            obj = obj[key]
        else:
            return None
    return obj


def process_dictionary_with_config(dictionary, config):
    """Обрабатывает один словарь согласно словарю-конфигу"""
    result = {}
    for key, value in config.items():
        if isinstance(value, list):
            result[key] = extract_nested_value(dictionary, value)
        elif isinstance(value, tuple):
            extracted_value = extract_nested_value(dictionary, value[0])
            if extracted_value is not None:
                operation = value[1]
                result[key] = operation(extracted_value)
            else:
                result[key] = None
    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    """Обрабатывает список словарей согласно словарю-конфигу"""
    result = []
    for dictionary in list_of_dicts:
        result.append(process_dictionary_with_config(dictionary, config))
    return result


def create_processor(config, list_processor=False):
    """Создает готовый процессор с предзагруженной конфигурацией"""
    def processor(dictionary):
        if list_processor:
            return process_list_of_dicts_with_config(dictionary, config)
        return process_dictionary_with_config(dictionary, config)
    return processor
