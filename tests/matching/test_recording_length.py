"""One rule for "is this as long as that recording?", in one place."""

from __future__ import annotations

import pytest

from core.matching.recording_length import durations_compatible, same_length


@pytest.mark.parametrize(("one", "other", "same"), [
    (200_000, 203_000, True), (203_000, 200_000, True), (200_000, 203_001, False),
    (1_800_000, 1_804_000, False),        # a long mix gets no more room
    ("200500", 200_000, True),
    (None, 200_000, None), (200_000, 0, None), (-5, 200_000, None), ("n/a", 200_000, None),
    (True, 200_000, None), (float("nan"), 200_000, None), (float("inf"), 200_000, None),
])
def test_the_rule(one, other, same):
    assert same_length(one, other) is same
    assert durations_compatible(one, other) is (same is not False)
