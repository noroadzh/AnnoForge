# Design: v1-hardening-oidc-mask-admin

See also: `docs/superpowers/specs/2026-12-03-v1-hardening-oidc-mask-admin-design.md`

## Decisions

1. **OIDC**: discovery + auth code + PKCE (S256). Store `state→verifier` in Redis with signed-cookie fallback for tests without Redis. Exchange code at token_endpoint; email from id_token claims or userinfo. JWKS verify when jwks_uri present.
2. **Mask**: overlay drawing on image annotator → PNG → existing `makeMaskAnnotation`; keep file upload.
3. **Admin**: `GET /api/v1/admin/me` → `{ is_platform_admin }`; hide Admin nav otherwise; login rejects `is_active=false`.
4. **Docs**: rewrite starter/MVP language for these features to 1.0.

## Risks

- IdP variance → stick to standard discovery fields; unit-test with mocks
- Redis down for OIDC state → cookie fallback must be HMAC-signed with JWT secret
