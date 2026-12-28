from flask import Flask, abort, request

app = Flask(__name__)

USERS = {
    "1": {"name": "alice", "email": "alice@example.com", "secret": "alice-secret"},
    "2": {"name": "bob", "email": "bob@example.com", "secret": "bob-secret"},
}


def current_user_id() -> str:
    """Simulate the logged-in user with a header for demo purposes."""
    return request.headers.get("X-User-Id", "1")


@app.route("/account")
def account():
    # FIXED: the account is derived from the authenticated user,
    # and requests for another account are rejected.
    user_id = current_user_id()
    requested_id = request.args.get("id", user_id)
    if requested_id != user_id:
        abort(403)
    user = USERS.get(user_id)
    if not user:
        abort(404)
    return user


if __name__ == "__main__":
    app.run(debug=True)
