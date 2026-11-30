from functions import (
    get_counts_strings,
    get_occurrences_counts,
    minMaxAvg,
    update_with_first_removing,
)
from unittest_print import print_results, print_test

empty_list: list[int] = []
empty_list_expected_result: dict[str, int] = {}
numbers: list[int] = [3, -2, 10, 4]
numbers_expected_result: dict[str, int] = {"minimal": -2, "maximal": 10, "avg": 4}

strings: list[str] = ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
strings_expected_result: list[str] = ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"]
strings_expected_dict: dict[int, list[str]] = {
    3: ["lmn"],
    2: ["y"],
    1: ["a", "ab", "vs"],
}
empty_strings: list[str] = []
empty_strings_expected_result: list[str] = []
empty_strings_expected_dict: dict[int, list[str]] = {}

cache_expected_update: list[tuple[str, int]] = [("a", 40), ("b", 20), ("c", 30)]
cache_expected_new: list[tuple[str, int]] = [("b", 20), ("c", 30), ("d", 40)]
cache_expected_under_limit: list[tuple[str, int]] = [("a", 10), ("b", 20), ("c", 30)]


print_test(
    f"minMaxAvg({empty_list})",
    empty_list_expected_result,
    minMaxAvg(empty_list),
)

print_test(
    f"minMaxAvg({numbers}), avg 3.75 is rounded to 4",
    numbers_expected_result,
    minMaxAvg(numbers),
)

print_test(
    f"get_occurrences_counts({strings})",
    strings_expected_result,
    get_occurrences_counts(strings),
)

print_test(
    f"get_occurrences_counts({empty_strings})",
    empty_strings_expected_result,
    get_occurrences_counts(empty_strings),
)

print_test(
    f"get_counts_strings({strings})",
    strings_expected_dict,
    get_counts_strings(strings),
)

print_test(
    f"get_counts_strings({empty_strings})",
    empty_strings_expected_dict,
    get_counts_strings(empty_strings),
)

cache: dict[str, int] = {"a": 10, "b": 20, "c": 30}
update_with_first_removing(cache, ("a", 40), 3)
print_test(
    'update_with_first_removing({"a": 10, "b": 20, "c": 30}, ("a", 40), 3)',
    cache_expected_update,
    list(cache.items()),
)

cache = {"a": 10, "b": 20, "c": 30}
update_with_first_removing(cache, ("d", 40), 3)
print_test(
    'update_with_first_removing({"a": 10, "b": 20, "c": 30}, ("d", 40), 3)',
    cache_expected_new,
    list(cache.items()),
)

cache = {"a": 10, "b": 20}
update_with_first_removing(cache, ("c", 30), 3)
print_test(
    'update_with_first_removing({"a": 10, "b": 20}, ("c", 30), 3)',
    cache_expected_under_limit,
    list(cache.items()),
)

print_results()
