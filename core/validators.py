import re
from typing import Tuple


PHONE_RE = re.compile(r'^\+2507\d{8}$')
NID_RE = re.compile(r'^1\d{15}$')


def validate_rwanda_phone(phone: str) -> bool:
    """Validate Rwanda phone numbers in +2507XXYYYYYY format."""
    if not isinstance(phone, str):
        return False
    return bool(PHONE_RE.match(phone))


def validate_nid(nid: str) -> bool:
    """Validate Rwandan National ID: 16 numeric digits, starts with '1'."""
    if not isinstance(nid, str):
        return False
    nid_clean = nid.strip()
    return bool(NID_RE.match(nid_clean))
