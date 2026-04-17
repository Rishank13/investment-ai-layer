import requests

BASE_URL = "http://localhost:8080/rankings"

def get_top_assets(duration):
    return requests.get(f"{BASE_URL}/top-assets?duration={duration}").json()

def get_low_volatility_assets(duration):
    return requests.get(f"{BASE_URL}/low-volatility?duration={duration}").json()

def get_high_cagr_assets(duration):
    return requests.get(f"{BASE_URL}/high-cagr?duration={duration}").json()

def get_consistent_assets():
    return requests.get(f"{BASE_URL}/consistent").json()