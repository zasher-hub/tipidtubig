"""Water estimates. The assumed values are round planning figures, not measurements."""

SHOWER_L_PER_MIN = 9.5
LAUNDRY_L_PER_LOAD = 60
DISH_TAP_L_PER_MIN = 6
DROPS_PER_ML = 20


def estimate_usage(people: int, shower_minutes: float, laundry_loads_per_week: float, dish_tap_minutes_per_day: float):
    shower = people * shower_minutes * SHOWER_L_PER_MIN
    laundry = laundry_loads_per_week * LAUNDRY_L_PER_LOAD / 7
    dishes = dish_tap_minutes_per_day * DISH_TAP_L_PER_MIN
    return {
        "shower_l_per_day": round(shower, 1),
        "laundry_l_per_day": round(laundry, 1),
        "dishes_l_per_day": round(dishes, 1),
        "total_l_per_day": round(shower + laundry + dishes, 1),
        "assumptions": f"One shower per person daily at {SHOWER_L_PER_MIN} L/min, {LAUNDRY_L_PER_LOAD} L per laundry load, "
                       f"dish tap {DISH_TAP_L_PER_MIN} L/min. Excludes toilet, drinking and cooking.",
    }


def estimate_bill(liters_per_day: float, rate_per_cubic_meter: float):
    cubic = liters_per_day * 30 / 1000
    return {
        "cubic_meters_per_month": round(cubic, 2),
        "estimated_php_per_month": round(cubic * rate_per_cubic_meter, 2),
        "assumptions": "30-day month, flat rate. Excludes minimum charges, tiers, fees and taxes.",
    }


def leak_loss(drips_per_minute: float, rate_per_cubic_meter: float):
    liters = drips_per_minute / DROPS_PER_ML * 60 * 24 * 30 / 1000
    return {
        "liters_per_month": round(liters, 1),
        "php_per_month": round(liters / 1000 * rate_per_cubic_meter, 2),
        "assumptions": f"{DROPS_PER_ML} drops = 1 mL, constant dripping, 30-day month, flat rate.",
    }
