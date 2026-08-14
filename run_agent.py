from __future__ import annotations

import argparse

from app.agent import VisionLanguageAgent
from app.config import DEFAULT_CONFIG
from app.sandbox import DesktopSandbox


def main() -> None:
    parser = argparse.ArgumentParser(description="Minimal VLM computer-use agent scaffold")
    parser.add_argument("--task", type=str, default=DEFAULT_CONFIG.default_task)
    parser.add_argument("--max-steps", type=int, default=DEFAULT_CONFIG.max_steps)
    args = parser.parse_args()

    sandbox = DesktopSandbox(screen_width=DEFAULT_CONFIG.screen_width, screen_height=DEFAULT_CONFIG.screen_height)
    agent = VisionLanguageAgent(DEFAULT_CONFIG)

    print(f"Task: {args.task}")
    for step in range(1, args.max_steps + 1):
        screenshot = sandbox.capture_screenshot()
        action = agent.decide_action(args.task, screenshot)
        print(f"Step {step}: {action}")

        if action.get("action") == "noop":
            break

        sandbox.execute_action(action)


if __name__ == "__main__":
    main()
