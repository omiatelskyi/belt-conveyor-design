# Belt Conveyor Design Calculator

Engineering calculations for belt conveyor design: capacity, belt speed,
drive power and belt tension estimates for horizontal and inclined conveyors.

Based on standard conveyor engineering practice (CEMA-style method):
volumetric capacity from trough cross-section, power from friction,
lift and material components, effective tension from drive power.

## Usage

```python
from src.conveyor import ConveyorInput, calculate

result = calculate(ConveyorInput(
    capacity_tph=500,        # required throughput, tonnes per hour
    material_density=1600,   # kg/m^3
    belt_width_mm=800,
    length_m=120,
    lift_m=12,
    belt_speed_ms=2.5,
))
print(result.drive_power_kw, result.effective_tension_n)
```

## Tests

```bash
python -m pytest tests/
```

## Author
Oleksii Miatelskyi — Mechanical Engineer (diploma design project, 1996:
Design of a Belt Conveyor, Kyiv National University of Construction
and Architecture).
