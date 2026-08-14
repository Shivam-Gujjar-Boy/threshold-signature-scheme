from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image

from app.config import DEFAULT_CONFIG, AgentConfig


@dataclass
class GroundedElement:
    label: str
    bbox: Tuple[int, int, int, int]
    score: float


class VisionLanguageAgent:
    """Minimal VLM agent scaffold for GUI control.

    This is intentionally lightweight. It models the core structure of a
    vision-language-action loop without depending on a full multimodal runtime.
    """

    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or DEFAULT_CONFIG

    def _extract_ui_candidates(self, image: Image.Image) -> List[GroundedElement]:
        width, height = image.size
        candidates: List[GroundedElement] = []
        for idx in range(6):
            x1 = random.randint(0, max(0, width - 160))
            y1 = random.randint(0, max(0, height - 160))
            x2 = min(width, x1 + random.randint(80, 200))
            y2 = min(height, y1 + random.randint(80, 200))
            score = 0.7 + 0.2 * random.random()
            candidates.append(GroundedElement(f"element_{idx + 1}", (x1, y1, x2, y2), score))
        return candidates

    def decide_action(
        self,
        task: str,
        screenshot: Image.Image,
        grounded_elements: Optional[List[GroundedElement]] = None,
    ) -> Dict[str, Any]:
        """Return a single action dict for a desktop agent loop."""
        elements = grounded_elements or self._extract_ui_candidates(screenshot)
        if not elements:
            return {"action": "noop", "reason": "No UI elements detected"}

        target = max(elements, key=lambda e: e.score)
        x_center = (target.bbox[0] + target.bbox[2]) // 2
        y_center = (target.bbox[1] + target.bbox[3]) // 2

        task_lower = task.lower()
        if "search" in task_lower or "browser" in task_lower:
            return {
                "action": "click",
                "x": x_center,
                "y": y_center,
                "target": target.label,
                "reason": "Likely UI element for browser or search interaction",
            }

        if "type" in task_lower or "enter" in task_lower:
            return {
                "action": "type",
                "text": "CS663",
                "reason": "Likely text-entry workflow",
            }

        return {
            "action": "click",
            "x": x_center,
            "y": y_center,
            "target": target.label,
            "reason": "Default grounded click action",
        }
