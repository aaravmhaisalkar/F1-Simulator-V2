class Driver():
    def __init__(self, name, team, pace, consistency, racecraft, wet_racing,team_name):
        #IF YOU ADD NUMBER BACK, ADD INTO THE INIT CLASS ^
        # self.number = number
        self.name = name
        self.team_rating = team
        self.pace = pace
        self.consistency = consistency
        self.racecraft = racecraft
        self.wet_racing = wet_racing
        self.team_name = team_name

class DriverState():
    def __init__(self, driver):
        #ALL NUMBERS INVOLVING LAPS ARE IN SECONDS (60 = 1 min)
        self.driver = driver #inheritance
    
        self.best_quali_lap = None 
        self.best_race_lap = None
        
        self.current_lap = None
        
        self.total_race_time = 0 #only used for races
        self.penalties = 0
        self.DNF = False
        
        #Quali sector times:
        self.quali_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }

        self.quali_best_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }
        
        #Race sector times:
        self.race_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }

        self.race_best_sector_times = {
            "s1" : None,
            "s2" : None,
            "s3" : None
        }
        
        self.grid_position = None
        self.current_position = None
        self.can_start_race = True
        
        
        self.DRS_available_s1= False
        self.DRS_available_s2= False
        self.DRS_available_s3= False

class DriverCar():
     def __init__(self, driver, car_setup, fuel_load, tyres):
        #ALL NUMBERS INVOLVING LAPS ARE IN SECONDS (60 = 1 min)
        self.driver = driver #inheritance
        self.current_tyres = tyres
        self.tyre_life = 0 #in laps
        self.damage = 0 #1-100 scale
        self.setup = car_setup #Low downforce, Medium downforce, High dornforce
        self.fuel_load = fuel_load

                