import numpy as np
from astropy.coordinates import EarthLocation, AltAz, SkyCoord
from astropy import units as u
from astropy.time import Time

def wgs84_to_ecef(lat, lon, alt):
    """
    Convert WGS84 Geodetic coordinates (lat, lon, alt) to ECEF XYZ.
    lat, lon in degrees, alt in meters.
    """
    loc = EarthLocation.from_geodetic(lon * u.deg, lat * u.deg, alt * u.m)
    return loc.value # (x, y, z) in meters

def ra_dec_to_vect(ra, dec):
    """
    Convert Celestial RA/Dec (degrees) to a unit direction vector in J2000.
    """
    ra_rad = np.radians(ra)
    dec_rad = np.radians(dec)
    
    x = np.cos(dec_rad) * np.cos(ra_rad)
    y = np.cos(dec_rad) * np.sin(ra_rad)
    z = np.sin(dec_rad)
    
    return np.array([x, y, z])

def get_station_vector(lat, lon, alt, ra, dec, time_str):
    """
    Get the ECEF unit vector pointing towards RA/Dec from a station location at a given time.
    Note: RA/Dec is usually in J2000 (ICRS). We need to rotate it to the terrestrial frame (ECEF).
    """
    # Using astropy for rigorous rotation
    t = Time(time_str)
    c = SkyCoord(ra=ra*u.deg, dec=dec*u.deg, frame='icrs')
    
    # Transform to ITRS (International Terrestrial Reference System) which is roughly ECEF
    itrs_coord = c.transform_to(EarthLocation.from_geodetic(lon * u.deg, lat * u.deg, alt * u.m).get_itrs(t))
    
    # This gives the position in ECEF. To get the direction vector from the station:
    # We want a unit vector in the ECEF frame.
    # Actually, easier:
    # 1. Convert RA/Dec to ITRS unit vector.
    itrs_unit = c.transform_to('itrs') # This handles the Earth's orientation (Sidereal time)
    # The 'itrs' frame is Earth-centered, Earth-fixed.
    
    # Note: itrs_unit.cartesian.x is the direction vector from Earth center.
    # But wait, RA/Dec are usually infinite distance (celestial). 
    # The direction from the station IS effectively the direction from the Earth center 
    # since parallax is negligible for stars, but for meteors, we need the RAY.
    # The RAY is: Origin = Station ECEF, Direction = J2000 vector rotated to ECEF.
    
    return itrs_unit.cartesian.xyz.value
