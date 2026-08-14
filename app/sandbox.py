from __future__ import annotations

from typing import Any, Dict, Optional

import pyautogui
from PIL import Image


class DesktopSandbox:
    """Simple desktop sandbox abstraction for GUI automation.

    This encapsulates the low-level desktop operations used by the agent:
    screenshot capture, mouse movement/clicking, keyboard input, and hotkeys.
    """

    def __init__(self, screen_width: int = 1920, screen_height: int = 1080):
        self.screen_width = screen_width
        self.screen_height = screen_height

    def capture_screenshot(self) -> Image.Image:
        image = pyautogui.screenshot(region=(0, 0, self.screen_width, self.screen_height))
        return image.convert("RGB")

    def click(self, x: int, y: int, button: str = "left") -> None:
        pyautogui.click(x=x, y=y, button=button)

    def move_mouse(self, x: int, y: int) -> None:
        pyautogui.moveTo(x, y)

    def type_text(self, text: str) -> None:
        pyautogui.typewrite(text)

    def press_hotkey(self, *keys: str) -> None:
        pyautogui.hotkey(*keys)

    def execute_action(self, action: Dict[str, Any]) -> None:
        action_name = action.get("action", "noop")

        if action_name == "click":
            x = int(action.get("x", self.screen_width // 2))
            y = int(action.get("y", self.screen_height // 2))
            self.click(x, y)
            return

        if action_name == "type":
            self.type_text(str(action.get("text", "")))
            return

        if action_name == "hotkey":
            self.press_hotkey(*action.get("keys", []) )
            return

        if action_name == "noop":
            return

        raise ValueError(f"Unsupported action: {action_name}")
