"""Inputs shared by the circulation studies and Blender, independent of saved results."""
from dataclasses import asdict, dataclass
import hashlib
import json
import math
from pathlib import Path
import tomllib

DEFAULT_MODEL = Path(__file__).resolve().parents[3] / 'heat-transport/coolant-circuit/parameters.toml'


@dataclass(frozen=True)
class Circulation:
    main: float  # SI throughout except fields with explicit suffixes
    branch: float
    wall: float
    hot_cover: float
    cold_cover: float
    total_flow: float
    loops: int
    hot: float
    cold: float
    pump_efficiency: float
    motor_efficiency: float
    gravity: float
    suction_z: float
    discharge_z: float
    main_k: float
    branch_k: float
    density_intercept: float
    density_slope: float
    outlet_reach_m: float
    inlet_length_m: float
    speed_rpm: float
    shaft_od_mm: float
    shaft_id_mm: float
    spacer_count: int
    spacer_height_mm: float
    spacer_od_mm: float
    spacer_id_mm: float
    spacer_pitch_radius_mm: float
    stud_mm: float

    def __post_init__(self):
        for name, value in asdict(self).items():
            if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
                raise ValueError(f'{name} must be finite and positive')
        if type(self.spacer_count) is not int or self.loops != 3:
            raise ValueError('Expected an integer spacer count and three circuits')
        if max(self.pump_efficiency, self.motor_efficiency) > 1:
            raise ValueError('Efficiency exceeds one')
        if not (self.shaft_id_mm < self.shaft_od_mm and
                self.stud_mm < self.spacer_id_mm < self.spacer_od_mm):
            raise ValueError('Check shaft bore, spacer bore and stud diameter')
        if self.branch >= self.main:
            raise ValueError('Branch bore must be smaller than main bore')
        if self.hot <= self.cold or self.density(self.hot) <= 0 or self.rise <= 0:
            raise ValueError('Check coolant temperatures, density and pump elevations')

    @property
    def rounded_gravity(self):
        # Preserve the two-decimal convention in the thermal and support studies.
        return round(self.gravity, 2)

    @property
    def flow(self):
        return self.total_flow / self.loops

    @property
    def mean(self):
        return (self.hot + self.cold) / 2

    @property
    def rise(self):
        return round(self.discharge_z - self.suction_z, 12)

    @property
    def shaft_ri(self):
        return self.shaft_id_mm / 2000

    @property
    def shaft_ro(self):
        return self.shaft_od_mm / 2000

    def density(self, temperature):
        return self.density_intercept - self.density_slope * temperature

    def fingerprint(self):
        # Exclude adopted outputs and file pins to avoid a circular pressure-result hash.
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()


def from_record(doc):
    if doc['schema_version'] != 3:
        raise ValueError('Expected coolant input schema 3')
    def quantity(table, key, unit):
        item = table[key]
        if item['unit'] != unit:
            raise ValueError(f'{key} requires {unit}')
        return item['value']
    pipes = doc['specifications']
    normal = doc['cases']['normal']
    gallery = doc['gallery']
    if set(pipes['common']) != {'bore', 'wall'}:
        raise ValueError('Expected common bore and wall')
    if set(pipes) != {'common', 'hot', 'cold'} or any(
            set(pipes[side]) != {'insulation'} for side in ('hot', 'cold')):
        raise ValueError('Specify bore and wall once under specifications.common')
    if 'mass_flow' in normal or set(gallery['circuits']) != {'101', '102', '103'}:
        raise ValueError('Derive mass flow from total flow and the three circuits')
    branch = gallery['branch_bore_mm']
    if type(branch) not in (float, int):
        raise ValueError('Expected numeric branch bore in mm')
    return Circulation(
        main=quantity(pipes['common'], 'bore', 'm'), branch=branch / 1000,
        wall=quantity(pipes['common'], 'wall', 'm'),
        hot_cover=quantity(pipes['hot'], 'insulation', 'm'),
        cold_cover=quantity(pipes['cold'], 'insulation', 'm'),
        total_flow=quantity(normal, 'total_mass_flow', 'kg/s'), loops=len(gallery['circuits']),
        hot=quantity(normal, 'hot_temperature', 'K'), cold=quantity(normal, 'cold_temperature', 'K'),
        pump_efficiency=quantity(normal, 'pump_efficiency', '1'),
        motor_efficiency=quantity(normal, 'motor_efficiency', '1'),
        gravity=gallery['gravity_m_s2'], suction_z=gallery['suction_z_m'],
        discharge_z=gallery['discharge_z_m'], **doc['hydraulics'], **doc['pump_geometry'])


def load(path=DEFAULT_MODEL):
    return from_record(tomllib.loads(Path(path).read_text()))


# Shared meridional rotor profiles (radius, elevation) in metres.
def hub(t):
    return .161 + .04*t + .194*t*t, -.215 + .318*t


def tip(t):
    return .389 + .1985*t**1.65, -.25 + .128*t
