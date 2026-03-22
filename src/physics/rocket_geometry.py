from dataclasses import dataclass


@dataclass
class RocketGeometry:
    total_length_mm: float = 2000.0
    body_diameter_mm: float = 200.0
    nose_length_mm: float = 300.0
    cg_location_mm: float = 1100.0

    fin_root_chord_mm: float = 300.0
    fin_tip_chord_mm: float = 150.0
    fin_span_mm: float = 180.0
    fin_sweep_mm: float = 100.0
    fin_thickness_mm: float = 6.0

    reference_area_mm2: float = None

    def __post_init__(self):
        if self.reference_area_mm2 is None:
            radius_mm = self.body_diameter_mm / 2.0
            self.reference_area_mm2 = 3.141592653589793 * (radius_mm ** 2)


FIN_COUNT_OPTIONS = [3, 4]

FIN_POSITION_STAGES_MM = {
    "stage_1": 1350.0,
    "stage_2": 1450.0,
    "stage_3": 1550.0,
}


def get_default_geometry():
    return RocketGeometry()