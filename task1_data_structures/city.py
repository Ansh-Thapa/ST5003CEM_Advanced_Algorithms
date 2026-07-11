class City:
    def __init__(self, city_id, name, latitude, longitude, population, distance=float("inf")):
        self.city_id = city_id
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.population = population
        self.distance = distance  # used later by the heap to find nearest city

    def __repr__(self):
        return f"City({self.city_id}, {self.name})"