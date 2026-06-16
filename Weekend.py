class RaceWeekend:
    def __init__(self, track, drivers):
        self.track = track
        self.drivers = drivers

        self.qualifying_results = None
        self.sprint_results = None
        self.race_results = None

        self.grid = None