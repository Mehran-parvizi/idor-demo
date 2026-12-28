# idor-demo

A minimal Flask app demonstrating an Insecure Direct Object Reference (IDOR) vulnerability and its fix.

## The vulnerability

`GET /account?id=<id>` returns the account of any user, regardless of who is logged in.

    curl -H "X-User-Id: 1" "http://localhost:5000/account?id=2"

User 1 (alice) receives user 2's (bob) data.

## The fix

The endpoint must derive the account from the authenticated session and reject requests for other accounts.

See the commit "fix: enforce object-level authorization".

## Run

    pip install -r requirements.txt
    python3 app.py

## Disclaimer

This app is intentionally vulnerable and is for learning only.
