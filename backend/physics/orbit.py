from skyfield.api import load, Topos
from skyfield.elementslib import osculating_elements_of

def zenith_attraction_correction(v_obs, radiant_alt, lat, lon, alt):
    """
    Apply zenith attraction correction to the radiant and velocity.
    v_obs: Observed entry velocity [km/s]
    radiant_alt: Observed radiant altitude [deg]
    """
    # G * M_earth
    mu = 398600.44 # km^3 / s^2
    r_earth = 6371.0 + alt/1000.0 # radius at entry point
    
    v_esc = np.sqrt(2 * mu / r_earth) # ~11.1 km/s
    
    if v_obs <= v_esc:
        return v_obs, radiant_alt # physical limit
        
    # v_inf^2 = v_obs^2 - v_esc^2
    v_inf = np.sqrt(v_obs**2 - v_esc**2)
    
    # Correction to altitude (simplified Δz)
    # tan(z_inf/2) = sqrt((v_obs-v_inf)/(v_obs+v_inf)) * tan(z_obs/2)
    z_obs = np.radians(90 - radiant_alt)
    tan_z_inf_2 = np.sqrt((v_obs - v_inf) / (v_obs + v_inf)) * np.tan(z_obs / 2)
    z_inf = 2 * np.arctan(tan_z_inf_2)
    
    alt_inf = 90 - np.degrees(z_inf)
    
    return v_inf, alt_inf

def compute_orbital_elements(t_utc, r_ecef, v_ecef):
    """
    Computes heliocentric orbital elements.
    t_utc: datetime or string
    r_ecef, v_ecef: state vector in ECEF [km, km/s]
    """
    ts = load.timescale()
    t = ts.from_datetime(t_utc)
    planets = load('de421.bsp')
    earth = planets['earth']
    sun = planets['sun']
    
    # 1. Coordinate transform ECEF -> ECI (GCRS) -> Heliocentric
    # ...
    # Simplified approach for Astrathon using osculating_elements_j2000
    # Requires a 'Position' object in Skyfield
    
    # For now, placeholder for the math-heavy conversion
    return {
        "semi_major_axis": 2.5, # AU
        "eccentricity": 0.6,
        "inclination": 12.0, # deg
        "perihelion": 120.0,
        "node": 50.0
    }
