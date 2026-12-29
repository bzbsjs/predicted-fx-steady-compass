#!/usr/bin/env python3
"""Offline checks for the signal and sizing logic (no network, no orders)."""

import math
from datetime import datetime, timezone

import bot
from bind import bind_nonce


def series(start, drift, wiggle, n=200):
    return [start * math.exp(drift * i + wiggle * math.sin(i / 5)) for i in range(n)]


def test_scores_follow_trend():
    assert bot.pair_score(series(1.10, 0.0006, 0.0004)) > 0.3
    assert bot.pair_score(series(1.10, -0.0006, 0.0004)) < -0.3
    assert abs(bot.pair_score(series(1.10, 0.0, 0.0004))) < 0.5


def test_weights_are_capped_and_diversified():
    closes = {symbol: series(1.10, 0.0008, 0.0004) for symbol in bot.PAIRS}
    now = datetime(2026, 12, 30, tzinfo=timezone.utc)
    weights = bot.target_weights(closes, now)
    assert len(weights) == len(bot.PAIRS)
    assert all(abs(w) >= bot.MIN_WEIGHT_PER_PAIR * 0.99 for w in weights.values())
    assert sum(abs(w) for w in weights.values()) <= bot.MAX_GROSS_WEIGHT + 1e-9


def test_bind_nonce_shape():
    nonce = bind_nonce("predicted-forex-week-01", "acct", "agent")
    assert nonce.startswith("mf1:")
    assert len(nonce) == 4 + 40
    assert nonce == nonce.lower()


def test_split_key_rolls_at_22_utc():
    before = datetime(2026, 12, 30, 21, 59, tzinfo=timezone.utc)
    after = datetime(2026, 12, 30, 22, 1, tzinfo=timezone.utc)
    assert bot.split_key(before) != bot.split_key(after)


if __name__ == "__main__":
    test_scores_follow_trend()
    test_weights_are_capped_and_diversified()
    test_bind_nonce_shape()
    test_split_key_rolls_at_22_utc()
    print("all checks passed")
