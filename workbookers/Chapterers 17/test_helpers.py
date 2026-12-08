"""Quick check for Chapter 17 Exercise 1 and 2 helpers."""
from workbook import LIMIT, within_limit, path_to_cleanup

assert within_limit(0) is False, "zero must fail"
assert within_limit(LIMIT + 1) is False, "over-limit must fail"
assert within_limit(1) is True, "one byte must pass"
assert within_limit(LIMIT) is True, "exact limit must pass"

assert path_to_cleanup("a.png", "a.png") is None, "same path needs no cleanup"
assert path_to_cleanup("old.png", "new.png") == "old.png", "replacement cleans old"
assert path_to_cleanup("old.png", None) == "old.png", "removal cleans old"
assert path_to_cleanup(None, "new.png") is None, "no old path means nothing to clean"

print("image helper checks passed")
