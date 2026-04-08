"""Rule-based inference loop for the AI Work Assistant Environment."""

from __future__ import annotations

from env.environment import AIWorkEnv


MODEL_NAME = "rule-based"
ENV_NAME = "ai_work_env"
MAX_STEPS = 5

ACTION_TO_ID = {
    "classify_email": 1,
    "assign_priority": 2,
    "extract_info": 1,
    "generate_response": 1,
}


def get_action(state: dict) -> str:
    """Choose an action using simple task rules."""

    if state["task_type"] == "email_triage":
        if "refund" in str(state["input"]).lower():
            return "classify_email"
        return "assign_priority"

    if state["task_type"] == "data_cleaning":
        return "extract_info"

    if state["task_type"] == "customer_support":
        return "generate_response"

    return "classify_email"


def main() -> None:
    """Run one episode using rule-based action selection."""

    env = AIWorkEnv()
    state = env.reset()

    print(f"[START] task={state['task_type']} env={ENV_NAME} model={MODEL_NAME}")

    done = False
    step_number = 0

    while not done and step_number < MAX_STEPS:
        step_number += 1

        action = get_action(state)
        action_id = ACTION_TO_ID.get(action, 1)

        state, reward, done, _info = env.step(action_id)
        done_text = "true" if done else "false"

        print(
            f"[STEP] step={step_number} action={action} "
            f"reward={reward} done={done_text} error=null"
        )


if __name__ == "__main__":
    main()
