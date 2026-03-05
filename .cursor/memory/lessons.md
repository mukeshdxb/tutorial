# Lessons Index

- [auth/login] Token expiry issues – see "Auth login – token skew" below.
- [billing/webhook] Stripe retries – see "Stripe webhook idempotency" below.

# Detailed Lessons

## Auth login – token skew
- [auth/login] Token expiry – clock skew between client and server → add 60s leeway.

## Stripe webhook idempotency
- [billing/webhook] Stripe retry webhooks – must be idempotent using event id.
