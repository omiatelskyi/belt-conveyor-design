"""Belt conveyor design calculations (CEMA-style simplified method)."""

from dataclasses import dataclass


@dataclass
class ConveyorInput:
    capacity_tph: float      # required throughput, tonnes per hour
    material_density: float  # bulk density, kg/m^3
    belt_width_mm: float     # belt width, mm
    length_m: float          # conveyor length (centres), m
    lift_m: float            # net lift, m (negative for decline)
    belt_speed_ms: float     # belt speed, m/s


@dataclass
class ConveyorResult:
    volumetric_flow_m3h: float
    required_trough_area_m2: float
    mass_per_m_kg: float
    friction_power_kw: float
    lift_power_kw: float
    drive_power_kw: float
    effective_tension_n: float


# Trough cross-section area per unit belt width (3-roll, 35 deg trough),
# simplified geometric factor, m^2 per m of belt width.
TROUGH_FACTOR = 0.145
# Friction coefficient equivalent for idlers and belt, typical value.
FRICTION_COEFF = 0.03
G = 9.81


def calculate(inp: ConveyorInput) -> ConveyorResult:
    if inp.belt_speed_ms <= 0:
        raise ValueError("belt speed must be positive")
    volumetric = inp.capacity_tph * 1000.0 / inp.material_density  # m^3/h
    area = volumetric / 3600.0 / inp.belt_speed_ms                 # m^2
    width_m = inp.belt_width_mm / 1000.0
    required_area = TROUGH_FACTOR * width_m * width_m
    if area > required_area:
        raise ValueError("belt too narrow for required capacity at this speed")
    mass_flow = inp.capacity_tph * 1000.0 / 3600.0                  # kg/s
    mass_per_m = mass_flow / inp.belt_speed_ms                     # kg/m
    friction_power = FRICTION_COEFF * G * mass_per_m * inp.length_m * inp.belt_speed_ms / 1000.0
    lift_power = mass_flow * G * inp.lift_m / 1000.0
    drive_power = friction_power + lift_power
    tension = drive_power * 1000.0 / inp.belt_speed_ms
    return ConveyorResult(
        volumetric_flow_m3h=volumetric,
        required_trough_area_m2=required_area,
        mass_per_m_kg=mass_per_m,
        friction_power_kw=friction_power,
        lift_power_kw=lift_power,
        drive_power_kw=drive_power,
        effective_tension_n=tension,
    )
