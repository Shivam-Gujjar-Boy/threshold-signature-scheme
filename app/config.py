from dataclasses import dataclass


@dataclass(frozen=True)
class AgentConfig:
    model_id: str = "Qwen/Qwen2-VL-7B-Instruct"
    screen_width: int = 1920
    screen_height: int = 1080
    default_task: str = "Open a browser and search for CS663 lecture notes"
    click_timeout_seconds: float = 0.1
    max_steps: int = 20


DEFAULT_CONFIG = AgentConfig()
