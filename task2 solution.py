city_map = {
    (42.36, -71.06): "Boston",
    (40.71, -74.01): "New York",
    (34.05, -118.24): "Los Angeles",
}

def find_city(lat: float, lon: float) -> str:
    return city_map.get((lat, lon), "Unknown")

print(find_city(40.71, -74.01))  # "New York"
print(find_city(0, 0))           # "Unknown"