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
    # VULNERABLE: the account id comes from the request parameter
    # and is not checked against the authenticated user.
    user_id = request.args.get("id", current_user_id())
    user = USERS.get(user_id)
    if not user:
        abort(404)
    return user


if __name__ == "__main__":
    app.run(debug=True)
