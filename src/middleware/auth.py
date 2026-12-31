"""Authentication middleware — demo: missing authorization on admin routes."""

def authenticate(request):
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    if not token:
        return None
    # Demo only: accept any non-empty token
    return {"sub": "user", "roles": []}


def auth_middleware(handler):
    def wrapped(request):
        user = authenticate(request)
        if user is None:
            return {"status": 401, "body": "unauthorized"}
        request.user = user
        # Missing: check roles before admin handlers
        return handler(request)

    return wrapped