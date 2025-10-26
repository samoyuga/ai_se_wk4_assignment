def sort_list_of_dicts_manual(data, key):
    """Sorts a list of dictionaries by a specified key manually."""
    # Using the sorted function with a lambda to access the key in each dict
    return sorted(data, key=lambda x: x[key])