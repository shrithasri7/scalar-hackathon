"""Simple Flask API for the AI Work Assistant Environment."""

from __future__ import annotations

from flask import Flask, jsonify, request
from flask_cors import CORS

from env.environment import AIWorkEnv


app = Flask(__name__)
CORS(app)

# Keep one shared environment instance for the simple demo API.
env = AIWorkEnv()

ACTION_TO_ID = {
    "classify_email": 1,
    "assign_priority": 2,
    "extract_info": 1,
    "generate_response": 1,
}


@app.get("/start")
def start() -> tuple:
    """Initialize the environment and return the first state."""

    state = env.reset()
    return jsonify(state), 200


@app.post("/step")
def step() -> tuple:
    """Apply an action and return the next state, reward, and done flag."""

    payload = request.get_json(silent=True) or {}
    action_name = str(payload.get("action", "classify_email"))
    action_id = ACTION_TO_ID.get(action_name, 1)

    state, reward, done, _info = env.step(action_id)

    return (
        jsonify(
            {
                "state": state,
                "reward": reward,
                "done": done,
            }
        ),
        200,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
