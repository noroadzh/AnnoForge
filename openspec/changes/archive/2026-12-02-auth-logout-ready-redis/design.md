# Design

Logout: require CurrentUser, return Response(status_code=204). Ready: SELECT 1 + redis PING (0.5s timeout); status ready|degraded|not_ready; HTTP 503 only if DB fails.
