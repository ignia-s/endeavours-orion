import pandas as pd
import requests
import io

GMN_DATA_URL = "https://globalmeteornetwork.org/data/trajectories/index.php"

def fetch_gmn_monthly_list(year, month):
    # This would parse the GMN directory. For now, we return a mock or sample URL.
    pass

def parse_gmn_csv(csv_content):
    """
    Parses a GMN observation CSV.
    Expected columns includes station ID, time, RA, Dec.
    """
    df = pd.read_csv(io.StringIO(csv_content))
    return df

def get_real_sample_event():
    # Return a structured sample for testing the pipeline
    return {
        "event_id": "20230512_213456",
        "stations": [
            {
                "id": "HR0001",
                "lat": 45.8, "lon": 16.0, "alt": 120,
                "obs_vectors": [
                    [0.1, 0.2, 0.9], # dummy vectors
                    [0.11, 0.21, 0.89]
                ],
                "timestamps": [0.0, 0.04],
                "magnitudes": [-2.0, -2.5]
            },
            {
                "id": "HR0002",
                "lat": 46.0, "lon": 16.5, "alt": 150,
                "obs_vectors": [
                    [0.05, 0.25, 0.92],
                    [0.06, 0.26, 0.91]
                ],
                "timestamps": [0.005, 0.045], # note the small offset
                "magnitudes": [-1.8, -2.3]
            }
        ]
    }
