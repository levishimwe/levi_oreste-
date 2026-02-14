# Threat Model (IshemaLink)

## 1) Insider Threat – Rogue Agent
**Risk:** A sector agent views or exports cargo data outside their sector.
**Mitigation in code:** Object-level filtering (`get_queryset`) and `IsOwnerOrReadOnly` ensure sector agents only access shipments in their own sector. Audit logs capture every read of sensitive views to support investigations.

## 2) Credential Stuffing / Brute Force
**Risk:** Attackers attempt repeated logins against shared devices or mobile accounts.
**Mitigation in code:** Login endpoints are rate-limited to `5/min` per IP. JWT refresh tokens are blacklisted on logout to prevent replay. Session auth is used for shared tablets.

## 3) Data Exposure at Rest
**Risk:** Database leakage reveals NIDs, tax IDs, or cargo values.
**Mitigation in code:** Sensitive fields (`nid_number`, `tax_id`) use Fernet encryption. Anonymization replaces personal data with "Redacted" on deletion request.
