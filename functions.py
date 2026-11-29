from functools import reduce
from itertools import islice


def _update_accum(acc: tuple[int, int, int], num: int) -> tuple[int, int, int]:
    minimal, maximal, sum = acc

    return min(minimal, num), max(maximal, num), sum + num


def minMaxAvg(numbers: list[int]) -> dict[str, int]:
    """
    returns dictionary with minimal, maximal and rounded to int avg values
    that is dictionary with three pairs if list isn't empty and with no pairs otherwise
    additional requirement: to use function "reduce" (from functools import reduce)
    """

    result: dict[str, int] = {}
    length = len(numbers)
    if length:
        minimal, maximal, sum = reduce(
            _update_accum,
            numbers,
            (numbers[0], numbers[0], 0),
        )
        result["minimal"] = minimal
        result["maximal"] = maximal
        result["avg"] = round(sum / length)

    return result


def _combine_occurrences_list(
    accum: list[str], item: tuple[int, list[str]]
) -> list[str]:
    quantity, strings_list = item
    for string in strings_list:
        accum.append(f"{string}=>{quantity}")
    return accum


def get_occurrences_counts(strings: list[str]) -> list[str]:
    """
    returns list of ordered strings
    each output string should have the following structure
    <string from the input list>=><occurrencies count>
    The output list should be sorted by two criteria:
      descending order of counts and ascending order of strings themselves
      example: input list is ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
      the output list is ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"]
    """

    counts_string = get_counts_strings(strings)
    return reduce(_combine_occurrences_list, counts_string.items(), [])


def get_counts_strings(strings: list[str]) -> dict[int, list[str]]:
    """
    returns dictionary with an occurrence count as a key and sorted list of
      strings with the count
    example:  input list is ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"],
    output dict is {3:["lmn"], 2:["y"], 1:["a","ab","vs"]}
    """

    stat: dict[str, int] = {}
    for string in strings:
        stat[string] = stat.setdefault(string, 0) + 1

    stat_reversed: dict[int, list[str]] = {}
    for string, quantity in stat.items():
        stat_reversed.setdefault(quantity, []).append(string)

    return {
        quantity: sorted(stat_reversed[quantity])
        for quantity in sorted(stat_reversed.keys(), key=lambda quantity: -quantity)
    }


def update_with_first_removing[K, V](
    cache: dict[K, V], entry: tuple[K, V], limit: int
) -> None:
    """
    if "cache" dictionary already has a key-value pair with first item of a given "entry" as the key
    the key-value pair will be updated with second item of the entry
    if "cache" dictionary doesn't have a such key-value pair the given "entry" should be added.
    But if the adding new pair will exeed a "limit" the first pair (isertion order) should be deleted
    Example: "cache" - {"a":10, "b":20, "c":30} update_with_first_removing(cache, ("a", 40),3) will update pair with key "a"
    and cache will be {"a":40, "b":20, "c":30}; update_with_first_removing(cache, ("d", 40),3) will add new pair,but
    remove the first one, so cache will be { "b":20, "c":30, "d":40}
    """
    key, value = entry
    cache[key] = value
    while len(cache) > limit:
        del cache[list(islice(cache, 1))[0]]
