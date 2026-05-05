import requests

def get_route(source, destination):
    # Convert place names → coordinates (geocoding)
    def geocode(place):
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": place,
            "format": "json",
            "limit": 1
        }
        headers = {"User-Agent": "TrafficSenseApp"}  # required
        res = requests.get(url, params=params, headers=headers).json()

        if not res:
           return {
             "distance": "N/A",
             "duration": "N/A",
             "traffic": "N/A",
             "coords": [(18.59, 73.75), (18.60, 73.76)]
    }

        return float(res[0]["lon"]), float(res[0]["lat"])

    src = geocode(source)
    dst = geocode(destination)

    if not src or not dst:
        return None

    # Get route from OSRM
    url = f"http://router.project-osrm.org/route/v1/driving/{src[0]},{src[1]};{dst[0]},{dst[1]}?overview=full&geometries=geojson"

    res = requests.get(url).json()

    if res["code"] != "Ok":
        return None

    route = res["routes"][0]

    distance_km = round(route["distance"] / 1000, 2)
    duration_min = round(route["duration"] / 60, 2)

    coords = [(lat, lon) for lon, lat in route["geometry"]["coordinates"]]

    return {
        "distance": f"{distance_km} km",
        "duration": f"{duration_min} mins",
        "traffic": f"{duration_min + 5} mins (estimated)",  # simple mock traffic
        "coords": coords
    }