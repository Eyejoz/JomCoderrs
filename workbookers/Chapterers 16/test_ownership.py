"""Quick check for Chapter 16 Exercise 2 ownership cases."""
from uuid import uuid4

from workbook import can_edit

owner = uuid4()
other = uuid4()

assert can_edit(None, owner) is False, "anonymous must be false"
assert can_edit(owner, owner) is True, "matching IDs must be true"
assert can_edit(other, owner) is False, "different IDs must be false"
print("ownership checks passed")
