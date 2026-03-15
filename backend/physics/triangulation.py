import numpy as np
from scipy.optimize import least_squares

def find_closest_point_to_rays(origins, directions):
    """
    Standard Line-of-Sight intersection (Midpoint method).
    Finds a single point that minimizes the sum of squared distances to multiple rays.
    """
    # Sum(I - d*d^T) * p = Sum(I - d*d^T) * o
    dim = origins.shape[1]
    sum_m = np.zeros((dim, dim))
    sum_b = np.zeros(dim)
    
    for o, d in zip(origins, directions):
        d = d / np.linalg.norm(d)
        m = np.eye(dim) - np.outer(d, d)
        sum_m += m
        sum_b += m @ o
        
    p = np.linalg.solve(sum_m, sum_b)
    return p

class MeteorSolver:
    def __init__(self, station_data):
        """
        station_data: List of dicts, each with:
            - origin: station ECEF [x, y, z]
            - obs_vectors: List of ECEF unit vectors over time
            - timestamps: List of timestamps (seconds relative to start)
        """
        self.station_data = station_data

    def residuals(self, params):
        """
        params: [q_x, q_y, q_z, v_x, v_y, v_z, t_offset1, t_offset2, ...]
        q: reference point on trajectory (at t=0)
        v: velocity vector (constant velocity model for triangulation phase)
        t_offsets: clock drift for stations relative to station 0.
        """
        q = params[:3]
        v = params[3:6]
        offsets = np.concatenate(([0], params[6:]))
        
        all_res = []
        for i, station in enumerate(self.station_data):
            offset = offsets[i]
            origin = station['origin']
            for obs_v, t in zip(station['obs_vectors'], station['timestamps']):
                # Predicted position on track
                p_track = q + v * (t + offset)
                # Predicted direction from station
                p_dir = p_track - origin
                p_dir = p_dir / np.linalg.norm(p_dir)
                
                # Residual is the angular distance (sine of angle)
                # or just the vector difference if unit vectors are used
                # cross product norm is sin(theta)
                res = np.cross(p_dir, obs_v)
                all_res.extend(res)
                
        return np.array(all_res)

    def solve(self):
        # Initial guess
        # Pick two stations, find a rough intersection
        # ... (simplification for now)
        q0 = np.array([0, 0, 6371000]) # Surface roughly
        v0 = np.array([0, 0, -30000])  # 30km/s down
        offsets0 = np.zeros(len(self.station_data) - 1)
        
        x0 = np.concatenate((q0, v0, offsets0))
        
        res = least_squares(self.residuals, x0, method='lm')
        return res.x
