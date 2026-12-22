from password_tools import check_strength, generate_password

def test_generated_password_contains_all_character_types():
    pw = generate_password(16)
    assert any(c.islower() for c in pw)
    assert any(c.isupper() for c in pw)
    assert any(c.isdigit() for c in pw)

def test_generated_password_has_requested_length():
    assert len(generate_password(20)) == 20


def test_common_password_is_very_weak():
    assert check_strength("password").score == 0


def test_long_mixed_password_is_strong():
    assert check_strength("Tr0ub4dor&3-Horse-Battery").score >= 3


def test_short_simple_password_is_weak():
    assert check_strength("abc").score <= 1