"""Single Blender adapter for the shared D-096 generator and the earlier source blank."""
import os
from pathlib import Path
import sys

hub = Path(os.environ.get('FAST_SALT_HUB', Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(hub.resolve()/'design/engineering'))
from fast_salt_engineering.steam_generator import load

SG = load()
ROWS = 364  # The source mesh precedes the 50-section cut and repeat.
LENGTH = (ROWS+1)*SG.tube.row_mm/1000
LEG = float(SG.reference.profile_leg_m)
SHORTEN = 8.085-LEG
HEIGHT = 10.3864-SHORTEN
SECTION_PITCH = SG.bundle.pitch_m
STOCK_LENGTH = SG.bundle.active_m
