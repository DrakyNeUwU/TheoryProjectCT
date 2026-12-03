"""Unit and integration tests for Role 2 planning & preorder modules."""

import pytest

from meal_planning import allocate_meals
from preorder_management import adjust_preorders


def test_preorder_switches_zero_and_four():
    res_zero = adjust_preorders(fixed_rice=5, fixed_noodles=3, switchable_to_noodles=0)
    assert res_zero["rice_preorders"] == 9
    assert res_zero["noodle_preorders"] == 3

    res_four = adjust_preorders(fixed_rice=5, fixed_noodles=3, switchable_to_noodles=4)
    assert res_four["rice_preorders"] == 5
    assert res_four["noodle_preorders"] == 7


def test_preorder_invalid_switch_raises():
    with pytest.raises(ValueError):
        adjust_preorders(fixed_rice=2, fixed_noodles=2, switchable_to_noodles=5)


def test_allocate_meals_respects_capacity_cap():
    result = allocate_meals(est_rice_demand=50, est_noodle_demand=35, max_capacity=65)
    assert result["total_allocated"] == 65
    assert result["prep_rice"] + result["prep_noodles"] == 65
    assert result["exceeds_capacity"] is True


def test_allocate_meals_under_capacity():
    result = allocate_meals(est_rice_demand=30, est_noodle_demand=20, max_capacity=65)
    assert result["prep_rice"] == 30
    assert result["prep_noodles"] == 20
    assert result["total_allocated"] == 50
    assert result["exceeds_capacity"] is False


def test_allocate_meals_respects_minimum_preorders():
    result = allocate_meals(
        est_rice_demand=55,
        est_noodle_demand=25,
        max_capacity=65,
        min_rice=10,
        min_noodles=20,
    )
    assert result["prep_rice"] >= 10
    assert result["prep_noodles"] >= 20
    assert result["total_allocated"] == 65
