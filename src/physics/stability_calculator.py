from src.physics.rocket_geometry import RocketGeometry


def calculate_nose_cp_mm(geometry: RocketGeometry):
    return 2.0 * geometry.nose_length_mm / 3.0


def calculate_fin_cp_mm(geometry: RocketGeometry, fin_le_x):
    mid_chord = (geometry.fin_root_chord_mm + geometry.fin_tip_chord_mm) / 2.0
    return fin_le_x + (mid_chord / 2.0) + (geometry.fin_sweep_mm / 3.0)


def calculate_total_cp_mm(geometry, fin_count, fin_le_x, cl):
    nose_cp = calculate_nose_cp_mm(geometry)
    fin_cp = calculate_fin_cp_mm(geometry, fin_le_x)

    nose_weight = 1.0
    fin_weight = max(0.1, fin_count * abs(cl))

    cp = (nose_cp * nose_weight + fin_cp * fin_weight) / (nose_weight + fin_weight)
    return cp


def calculate_static_margin(geometry, cp):
    return (cp - geometry.cg_location_mm) / geometry.body_diameter_mm


def calculate_stability_metrics(geometry, fin_count, fin_le_x, cl):
    cp = calculate_total_cp_mm(geometry, fin_count, fin_le_x, cl)
    sm = calculate_static_margin(geometry, cp)

    return {
        "cp_location_mm": cp,
        "static_margin": sm,
    }