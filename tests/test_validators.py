from core.validators import validate_rwanda_phone, validate_nid


def test_valid_phone():
    assert validate_rwanda_phone('+250788123456')


def test_invalid_phone():
    assert not validate_rwanda_phone('0788123456')


def test_valid_nid():
    assert validate_nid('1000000000000000')


def test_invalid_nid_length():
    assert not validate_nid('123')


def test_invalid_nid_prefix():
    assert not validate_nid('2000000000000000')
