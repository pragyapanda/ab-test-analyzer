from pathlib import Path

import pandas as pd
import pytest

from ab_testing import analyze

DATA = Path(__file__).resolve().parent.parent / 'data'


def test_analyze_on_csv_data():
    users_a = pd.read_csv(DATA / 'users_a.csv')
    users_b = pd.read_csv(DATA / 'users_b.csv')

    result = analyze(users_a, users_b)

    for rate in [*result['rates_a'].values(), *result['rates_b'].values()]:
        assert 0 <= rate <= 1
    assert sum(result['rates_a'].values()) == pytest.approx(1)
    assert 0 <= result['p_value'] <= 1
    # Both sample groups have 2 email and 1 social signup, so no difference
    assert result['counts_a'] == result['counts_b'] == {'email': 2, 'social': 1}
    assert result['significant'] is False


def test_analyze_detects_clear_difference():
    # Group B signs up mostly through social, group A mostly through email
    users_a = pd.DataFrame({'signup_method': ['email'] * 90 + ['social'] * 10})
    users_b = pd.DataFrame({'signup_method': ['email'] * 20 + ['social'] * 80})

    result = analyze(users_a, users_b)

    assert result['rates_a']['social'] == 0.1
    assert result['rates_b']['social'] == 0.8
    assert result['p_value'] < 0.05
    assert result['significant'] is True
    assert result['verdict'].startswith('Groups A and B differ')
