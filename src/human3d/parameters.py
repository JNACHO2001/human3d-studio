"""Backend-independent normalized body controls; not physical mass estimates."""
from dataclasses import dataclass, fields
from math import isfinite


@dataclass(frozen=True, slots=True)
class BodyParameters:
    height_cm: float = 170.0
    body_volume: float = 0.5
    muscularity: float = 0.5
    abdomen: float = 0.5
    chest: float = 0.5
    arms: float = 0.5
    legs: float = 0.5
    hips: float = 0.5

    def __post_init__(self):
        for field in fields(self):
            value = getattr(self, field.name)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
                raise ValueError(f'{field.name} must be a finite number')
            low, high = (100, 230) if field.name == 'height_cm' else (0, 1)
            if not low <= value <= high:
                raise ValueError(f'{field.name} must be in [{low}, {high}]')

    @property
    def height_m(self) -> float:
        return self.height_cm / 100
