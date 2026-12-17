import pytest

from src.conveyor import ConveyorInput, calculate


def base(**kw):
    data = dict(capacity_tph=500, material_density=1600, belt_width_mm=800,
                length_m=120, lift_m=12, belt_speed_ms=2.5)
    data.update(kw)
    return ConveyorInput(**data)


def test_horizontal_no_lift_power():
    r = calculate(base(lift_m=0))
    assert r.lift_power_kw == 0
    assert r.drive_power_kw == pytest.approx(r.friction_power_kw)


def test_lift_adds_power():
    flat = calculate(base(lift_m=0))
    lifted = calculate(base(lift_m=12))
    assert lifted.drive_power_kw > flat.drive_power_kw


def test_tension_positive():
    r = calculate(base())
    assert r.effective_tension_n > 0


def test_too_narrow_belt_rejected():
    with pytest.raises(ValueError):
        calculate(base(belt_width_mm=300, belt_speed_ms=1.0))
