from typing import Callable, Iterable, List, Dict, Any, Optional, Tuple


def _normalize_for_sort(value: Any) -> Tuple[int, Any]:
    """
    Normalize a value so it can be compared consistently:
    - Return (0, number) for numeric values (ints or floats)
    - Return (1, string) for non-numeric values (converted to str)
    - Missing/None should be handled by caller via presence flag, but we guard here too.
    The first element is a type rank so different categories don't get compared directly.
    """
    if value is None:
        return (2, "")  # rare; treat as highest rank within normalization
    # Try integer first, then float
    try:
        # bool is subclass of int; if you want to treat bool separately adjust here
        iv = int(value)
        # if value was '28' this will succeed; if value was 28.5 int(28.5) works but we prefer float when appropriate
        # detect if original looks like a float (contains '.' or is float instance)
        if isinstance(value, float) or (isinstance(value, str) and ('.' in value or 'e' in value.lower())):
            # try float conversion instead to preserve fractional part
            fv = float(value)
            return (0, fv)
        return (0, iv)
    except (ValueError, TypeError):
        pass

    try:
        fv = float(value)
        return (0, fv)
    except (ValueError, TypeError):
        pass

    # Fallback: convert to string
    return (1, str(value))


def sort_dicts(
    dicts: Iterable[Dict[str, Any]],
    sort_key: Optional[str] = None,
    key_func: Optional[Callable[[Dict[str, Any]], Any]] = None,
    reverse: bool = False,
    in_place: bool = False,
    missing_last: bool = True,
) -> List[Dict[str, Any]]:
    """
    Sort a list (or iterable) of dictionaries.

    If key_func is provided it is used directly. Otherwise sort_key is used and
    values are normalized so mixed types (e.g., '28' and 30) won't raise TypeError.
    """
    items = list(dicts)

    if key_func is None:
        if sort_key is None:
            raise ValueError("Either sort_key or key_func must be provided")

        def key_func(d: Dict[str, Any]):
            has = sort_key in d
            raw = d.get(sort_key)
            type_rank, normalized = _normalize_for_sort(raw)
            # missing_last True -> present should sort before missing, so missing_flag = not has
            # final tuple: (missing_flag, type_rank, normalized_value)
            missing_flag = (not has) if missing_last else (has)
            return (missing_flag, type_rank, normalized)

    if in_place:
        if not isinstance(items, list):
            raise TypeError("in_place=True requires a list input")
        items.sort(key=key_func, reverse=reverse)
        return items
    else:
        return sorted(items, key=key_func, reverse=reverse)


def main():
    people = [
        {"name": "Alice", "age": 30, "salary": 70000},
        {"name": "Bob", "age": 25},  # missing salary
        {"name": "Carol", "age": 25, "salary": 65000},
        {"name": "Dave", "salary": 80000},  # missing age
        {"name": "Eve", "age": "28", "salary": "72000"},  # age & salary as strings
    ]

    print("Original list:")
    for p in people:
        print(" ", p)
    print()

    # 1) Sort by 'age' (missing ages go to the end)
    sorted_by_age = sort_dicts(people, sort_key="age", missing_last=True)
    print("Sorted by age (missing ages last):")
    for p in sorted_by_age:
        print(" ", p)
    print()

    # 2) Sort by 'salary' descending, in-place on a copy,
    #    normalizing salary to numbers where possible
    def salary_key(d):
        raw = d.get("salary")
        # Use the same normalizer to produce a tuple comparable across entries
        type_rank, normalized = _normalize_for_sort(raw)
        missing_flag = not ("salary" in d)
        return (missing_flag, type_rank, normalized)

    people_copy = [dict(p) for p in people]
    sort_dicts(people_copy, key_func=salary_key, reverse=True, in_place=True)
    print("Sorted by salary descending (in-place on a copy):")
    for p in people_copy:
        print(" ", p)
    print()

    # 3) Demonstrate custom key (normalized age) — same result as using sort_key here
    def normalized_age_key(d):
        has = "age" in d
        type_rank, normalized = _normalize_for_sort(d.get("age"))
        missing_flag = not has
        return (missing_flag, type_rank, normalized)

    sorted_by_normalized_age = sort_dicts(people, key_func=normalized_age_key)
    print("Sorted by normalized age (strings converted to numbers where possible):")
    for p in sorted_by_normalized_age:
        print(" ", p)
    print()

    print("Original list after non-in-place operations (unchanged):")
    for p in people:
        print(" ", p)


if __name__ == "__main__":
    main()