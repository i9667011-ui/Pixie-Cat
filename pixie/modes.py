import random
from dataclasses import dataclass


@dataclass(frozen=True)
class EmotionMode:
    key: str
    label: str
    asset: str | None
    fps: int
    tint: tuple[float, float, float] | None
    lines: tuple[str, ...]


MODES: dict[str, EmotionMode] = {
    "auto": EmotionMode(
        key="auto",
        label="Auto (Wander)",
        asset=None,
        fps=12,
        tint=None,
        lines=(
            "Meow~",
            "Just exploring your desktop.",
            "Click me to run, right-click for modes!",
        ),
    ),
    "supportive": EmotionMode(
        key="supportive",
        label="Supportive",
        asset="assets/happy.gif",
        fps=12,
        tint=(1.0, 0.90, 0.94),
        lines=(
            "You're doing better than you think.",
            "One small step at a time. I've got you.",
            "Take a deep breath. You've got this.",
            "Proud of you for showing up today.",
            "Progress over perfection. Keep going!",
        ),
    ),
    "angry": EmotionMode(
        key="angry",
        label="Angry",
        asset="assets/attack.gif",
        fps=14,
        tint=(1.0, 0.52, 0.52),
        lines=(
            "Hiss! Back to work!",
            "Don't poke me unless it's important.",
            "Who gave you permission to slack off?",
            "I'm watching every keystroke. Move!",
            "Touch my ears again and see what happens.",
        ),
    ),
    "dark_motivation": EmotionMode(
        key="dark_motivation",
        label="Dark Motivation",
        asset="assets/idle.gif",
        fps=10,
        tint=(0.74, 0.58, 0.96),
        lines=(
            "Nobody is coming to save you. Lock in.",
            "Comfort is a slow poison. Keep moving.",
            "They doubted you. Make them watch.",
            "Rest when it's done, not when you're tired.",
            "Silence the noise. Execute.",
            "Pain is temporary. Regret is forever.",
        ),
    ),
    "chill": EmotionMode(
        key="chill",
        label="Chill",
        asset="assets/sit.gif",
        fps=4,
        tint=(0.86, 0.94, 1.0),
        lines=(
            "Just vibing on your screen.",
            "Hydrate and unclench your jaw.",
            "Slow is smooth, smooth is fast.",
            "Everything is fine. Purr~",
        ),
    ),
}

MODE_ORDER: tuple[str, ...] = (
    "auto",
    "supportive",
    "angry",
    "dark_motivation",
    "chill",
)


def pick_line(mode_key: str) -> str:
    mode = MODES.get(mode_key, MODES["auto"])
    return random.choice(mode.lines)
