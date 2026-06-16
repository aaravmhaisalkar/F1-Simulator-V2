class Session():
    def __init__(self, race_weekend, weather):
        self.race_weekend = race_weekend
        self.weather = weather
        
        #Chose not to do flags, a whole lot of effort for nothing imo
        #I used to think flags were a localized penalty, like s1 is at 35% less speed
        
        self.VSC = False
        self.SC = False
        
        #all of the sector times, these are then used for driver lap times
        self.s1 = self.race_weekend.track["s1"]
        self.s2 = self.race_weekend.track["s2"]
        self.s3 = self.race_weekend.track["s3"]

        
        self.quali_best_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }
        
        self.race_best_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }
    
        self.best_quali_lap = None
        self.best_race_lap = None
        
        self.incidents = []
        
        self.driver_roster = self.race_weekend.drivers
        
    def deploy_sc(self, type):
        if type == "SC":
            self.SC = True
        if type == "VSC":
            self.VSC = True
    
    def clear_sc(self, type):
        if type == "SC":
            self.SC = False
        if type == "VSC":
            self.VSC = False
            
    def update_weather(self, new_weather):
        self.weather = new_weather
    
    def register_incident(self, incident_type, sector, severity):
        self.incidents.append({
            "type": incident_type,
            "sector": sector,
            "severity": severity
        })
        
        if severity == "Minor":
            return
        if severity == "Major":
            self.deploy_sc("VSC")
            
        if severity == "Terminal":
            self.deploy_sc("SC")
    
            