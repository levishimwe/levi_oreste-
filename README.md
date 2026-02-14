# IshemaLink Security & Compliance

This project implements the Formative 2 security and compliance requirements for IshemaLink using Django REST Framework and SQLite.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open Swagger at `http://127.0.0.1:8000/api/docs/`.

## Security Decisions
- **Login rate limit**: `5/min` per IP on login endpoints to stop brute force while still allowing genuine users with spotty connectivity.
- **JWT access lifetime**: 15 minutes; **refresh**: 7 days, balancing security with offline-friendly access for drivers.
- **JWT blacklist**: refresh tokens are blacklisted on logout to force re-authentication.
- **Session auth**: web dashboard users use server-side sessions for shared devices.
- **Field encryption**: `nid_number` and `tax_id` are encrypted at rest using Fernet.
	Generate a key with: `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`

## Role Matrix (RBAC)
| Role | Can View Own Shipments | Can View Sector Shipments | Can View All | Can Write | Special Endpoints |
|---|---|---|---|---|---|
| Customer | ✅ | ❌ | ❌ | ✅ (own) | `/api/shipments/` |
| Driver | ✅ (no price) | ❌ | ❌ | ✅ (own) | `/api/shipments/` |
| Sector Agent | ❌ | ✅ | ❌ | ❌ | `/api/ops/sector-stats/` |
| Gov Official | ✅ | ✅ | ✅ (read-only) | ❌ | `/api/gov/manifests/` |
| Admin | ✅ | ✅ | ✅ | ✅ | `/api/rbac/*`, `/api/compliance/*` |

## Key Endpoints
- **Auth**: `/api/auth/login/session/`, `/api/auth/token/obtain/`, `/api/auth/token/refresh/`, `/api/auth/logout/`, `/api/auth/whoami/`, `/api/auth/password/change/`
- **Identity**: `/api/identity/register/`, `/api/identity/verify-otp/`, `/api/identity/kyc/nid/`, `/api/identity/recover/initiate/`, `/api/identity/recover/confirm/`, `/api/identity/status/`
- **Privacy**: `/api/privacy/my-data/`, `/api/privacy/anonymize/`, `/api/privacy/consent-history/`
- **Compliance**: `/api/compliance/audit-logs/`, `/api/compliance/report/`
- **RBAC**: `/api/rbac/roles/`, `/api/rbac/assign/`
- **Ops/Gov**: `/api/ops/sector-stats/`, `/api/gov/manifests/`

## Notes
- OTPs are simulated: returned in the response for demo purposes and expire after 5 minutes. OTP reuse is blocked and retry-limited (5 attempts).
- Rate limit headers are described in the API docs. When throttled, DRF returns `429`.
- Use `FERNET_KEY` in `.env` for encryption keys; keep it secret in production.

## Threat Model
See `docs/threat_model.md`.
