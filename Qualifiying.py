from Session import Session
from Driver import Driver,DriverState,DriverCar

import random

class Qualifiying():
    def __init__(self, session):
        self.session = session
        self.drivers = []
        self.track_evo = 1
        self.moving_on_grid = []
        self.q1 = []
        self.q2 = []
        self.q3 = []
        self.final_grid = []
        self.tyre_multipliers = {
                "Soft": 0.96,
                "Medium": 0.98,
                "Hard": 1.00,
                "Inter": 1.05,
                "Wet": 1.10
            }
        self.setup_multipliers = {
            "Low Downforce": .98,
            "Medium Downforce": 1,
            "High Downforce": 1.02
        }

    def format_value(self,value):
        minutes = round(value//60)
        seconds = round(value%60,3)
        if minutes == 0:
            return f'{seconds}'
        else:
            return f'{minutes}:{seconds}'
        
    def pre_quali(self):
        for driver in self.session.driver_roster:
            if self.session.race_weekend.track["track_type"] in ["Technical", "Street"]:
                setup = "High Downforce"
                fuel_load = random.randint(5,15)
            elif self.session.race_weekend.track["track_type"] == "Mixed":
                setup = "Medium Downforce" 
                fuel_load = random.randint(4,13)
            elif self.session.race_weekend.track["track_type"] == "High-Speed":
                setup = "Low Downforce" 
                fuel_load = random.randint(3,10)
            
            driver_state = DriverState(driver)
            driver_state.DRS_available_s1 = True
            driver_state.DRS_available_s2 = True
            driver_state.DRS_available_s3 = True
            driver_car = DriverCar(driver, setup, fuel_load, "Soft")
            
            driver_info = {
                "driver": driver,
                "state": driver_state,
                "car": driver_car
            }
            
            self.drivers.append(driver_info)
    
    def reset_times(self, active_drivers):
        for driver_info in active_drivers:
            driver_object = driver_info["driver"]
            state = driver_info["state"]
            car = driver_info["car"]
            
            state.quali_sector_times['s1'] = None
            state.quali_sector_times['s2'] = None
            state.quali_sector_times['s3'] = None
            
            state.quali_best_sector_times['s1'] = None
            state.quali_best_sector_times['s2'] = None
            state.quali_best_sector_times['s3'] = None
        
        self.session.quali_best_sector_times['s1'] = None
        self.session.quali_best_sector_times['s2'] = None
        self.session.quali_best_sector_times['s3'] = None
    
    def calculate_stats(self,value):
        value=  1 + ((100 - value) / 900) 
        return value
    
    def calculate_fuel_effect(self, fuel_load):
        return 1 + (fuel_load * 0.00015)
    
    def simulate_sector(self, sector_number, active_drivers):
        for driver_info in active_drivers:
            base_sector = getattr(self.session, sector_number)
            # - Take base sector and add variable time (multiply by .95 to 1.05)
            edited_base_sector_time = base_sector * random.uniform(.985, 1.015)
            driver_object = driver_info["driver"]
            car = driver_info["car"]
            state = driver_info["state"]
            
            edited_base_sector_time *= self.calculate_fuel_effect(car.fuel_load)

            # - Take sector time and multiply by fuel load (variable)
            # - Take sector time and multiply by tyres (variable)
            # - Take sector time and multiply by track_evo
            # - Take sector time and multiply by car setup (more or less fixed)
            tyre_multiplier = self.tyre_multipliers.get(car.current_tyres, 1)
            edited_base_sector_time *= tyre_multiplier
            edited_base_sector_time *= self.track_evo
            setup_multiplier = self.setup_multipliers.get(car.setup, 1)
            edited_base_sector_time *= setup_multiplier
            
            # - Take sector time and multiply by pace (fixed stat for every driver)
            edited_base_sector_time *= self.calculate_stats(driver_object.pace)
            
            # - Take sector time and multiply by team rating (fixed stat for every team)
            edited_base_sector_time *= self.calculate_stats(driver_object.team_rating)
            
            # - Take sector time and subtract .1 for all DRS zones
            DRS_available = getattr(state, f'DRS_available_{sector_number}')
            if DRS_available:
                edited_base_sector_time -= .1
                
            # - Take sector time and subtract .1 for ERS "Hot-Lap" Mode
            ERS_HotLap_Mode = .1
            edited_base_sector_time -= ERS_HotLap_Mode
            
            
            
            
            
            #Sets current sector time into the saved one
            state.quali_sector_times[f'{sector_number}'] = edited_base_sector_time
            
            #OLD CODE:
            #setattr(state, f'quali_{sector_number}', edited_base_sector_time)
            # driver_best_sector_time = getattr(state, f'best_quali_{sector_number}')
            # session_best_sector_time = getattr(self.session, f'best_quali_{sector_number}')
            
            #Gets DRIVER best time for the sector
            driver_best_sector_time = state.quali_best_sector_times[f'{sector_number}']
            #Gets SESSION best time for the sector
            session_best_sector_time = self.session.quali_best_sector_times[f'{sector_number}']
            
            if driver_best_sector_time is None or driver_best_sector_time == 0:
                # setattr(state, f'best_quali_{sector_number}', edited_base_sector_time)
                state.quali_best_sector_times[f'{sector_number}'] = edited_base_sector_time
            if session_best_sector_time is None or session_best_sector_time == 0:
                # setattr(self.session, f'best_quali_{sector_number}', edited_base_sector_time)
                self.session.quali_best_sector_times[f'{sector_number}'] = edited_base_sector_time
            
            
            # driver_best_sector_time = getattr(state, f'best_quali_{sector_number}')
            # session_best_sector_time = getattr(self.session, f'best_quali_{sector_number}')
            
            #Gets DRIVER best time for the sector, again
            driver_best_sector_time = state.quali_best_sector_times[f'{sector_number}']
            #Gets SESSION best time for the sector, again
            session_best_sector_time = self.session.quali_best_sector_times[f'{sector_number}']
            
            if driver_best_sector_time > edited_base_sector_time:
                # setattr(state, f'best_quali_{sector_number}', edited_base_sector_time)
                state.quali_best_sector_times[f'{sector_number}'] = edited_base_sector_time
            if session_best_sector_time > edited_base_sector_time:
                # setattr(self.session, f'best_quali_{sector_number}', edited_base_sector_time)
                self.session.quali_best_sector_times[f'{sector_number}'] = edited_base_sector_time
                 
    def full_lap_simulation(self, active_drivers):
        self.simulate_sector("s1", active_drivers)
        self.simulate_sector("s2", active_drivers)
        self.simulate_sector("s3", active_drivers)
        
        for driver_info in active_drivers:
            driver_object = driver_info["driver"]
            state = driver_info["state"]
            car = driver_info["car"]

            # s1 = getattr(state, "quali_s1")
            # s2 = getattr(state, "quali_s2")
            # s3 = getattr(state, "quali_s3")
            
            s1, s2, s3 = state.quali_sector_times.values()
            
            full_lap = s1+s2+s3
            
            driver_best_lap = state.best_quali_lap
            session_best_lap = self.session.best_quali_lap
            
            # setattr(state, "current_lap", full_lap)
            state.current_lap = full_lap
            
            if driver_best_lap is None or driver_best_lap == 0:
                # setattr(state, 'best_quali_lap', full_lap)
                state.best_quali_lap = full_lap
            if session_best_lap is None or session_best_lap == 0:
                # setattr(self.session, 'best_quali_lap', full_lap)
                self.session.best_quali_lap = full_lap
            
            driver_best_lap = state.best_quali_lap
            session_best_lap = self.session.best_quali_lap
            
            if driver_best_lap > full_lap:
                # setattr(state, 'best_quali_lap', full_lap)
                state.best_quali_lap = full_lap
            if session_best_lap > full_lap:
                # setattr(self.session, 'best_quali_lap', full_lap)
                self.session.best_quali_lap = full_lap
                
    def print_session_times(self, driver_list, eliminated_drivers):
        for i,driver_info in enumerate(driver_list):   
            driver_object = driver_info[1]["driver"]
            state = driver_info[1]["state"]
            car = driver_info[1]["car"]
        
            if i == 0:
                time = "Interval"
            else:
                time = f'+{self.format_value((state.best_quali_lap - self.session.best_quali_lap))}'
            
            # time = self.format_value(state.best_quali_lap)
            
            
            print(f'P{i+1:<3}  {driver_object.name:<25}{driver_object.team_name:<20}    {time}')
            
        if eliminated_drivers == None:
            return
        
        print("------- ELIMINATED -------")
                
        for i,driver_info in enumerate(eliminated_drivers):   
            driver_object = driver_info[1]["driver"]
            state = driver_info[1]["state"]
            car = driver_info[1]["car"]
            
            position_offset = len(driver_list) + 1
            
            time = f'+{self.format_value((state.best_quali_lap - self.session.best_quali_lap))}'
            
            # time = self.format_value(state.best_quali_lap)
            
            print(f'P{i+position_offset:<3}  {driver_object.name:<25}{driver_object.team_name:<20}    {time}')
            
    def simulate_qualifiying_1(self):
        self.track_evo = 1
        
        for i in range(4):
            self.track_evo -= 0.002
            self.full_lap_simulation(self.drivers)
        
        number_grid = []
        for driver_info in self.drivers:
            driver_object = driver_info["driver"]
            state = driver_info["state"]
            car = driver_info["car"]
            
            number_grid.append((state.best_quali_lap,driver_info))
            
        number_grid.sort()
        
        final_grid = [i[1] for i in number_grid]
        
        
        self.q1 = final_grid[15:]
        self.moving_on_grid = final_grid[:15]
        self.print_session_times(number_grid[:15], number_grid[15:])
        self.reset_times(self.moving_on_grid)
    
    def simulate_qualifiying_2(self):
        #Safety Net
        self.reset_times(self.moving_on_grid)
        
        for i in range(4):
            self.track_evo -= 0.002
            self.full_lap_simulation(self.moving_on_grid)
        
        number_grid = []
        for driver_info in self.moving_on_grid:
            driver_object = driver_info["driver"]
            state = driver_info["state"]
            car = driver_info["car"]
            
            number_grid.append((state.best_quali_lap,driver_info))
            
        number_grid.sort()
        
        final_grid = [i[1] for i in number_grid]
        
        self.q2 = final_grid[10:]
        self.moving_on_grid = final_grid[:10]
        self.print_session_times(number_grid[:10], number_grid[10:])
        self.reset_times(self.moving_on_grid)
        
    def simulate_qualifiying_3(self):
        self.reset_times(self.moving_on_grid)
        
        for i in range(4):
            self.track_evo -= 0.002
            self.full_lap_simulation(self.moving_on_grid)
        
        number_grid = []
        for driver_info in self.moving_on_grid:
            driver_object = driver_info["driver"]
            state = driver_info["state"]
            car = driver_info["car"]
            
            number_grid.append((state.best_quali_lap,driver_info))
            
        number_grid.sort()
        
        final_grid = [i[1] for i in number_grid]
        
        self.print_session_times(number_grid[:15], None)
        
        self.q3 = final_grid
    
    def full_qualifiying_simulate(self):
        print(f"=== TRACK: {self.session.race_weekend.track["name"]} --- WEATHER: {self.session.weather} ===\n")
        print("=== QUALIFYING 1 ===")
        self.simulate_qualifiying_1()
        print("\n=== QUALIFYING 2 ===")
        self.simulate_qualifiying_2()
        print("\n=== QUALIFYING 3 ===")
        self.simulate_qualifiying_3()
        
        for i in self.q3:
            self.final_grid.append(i)
        for i in self.q2:
            self.final_grid.append(i)
        for i in self.q1:
            self.final_grid.append(i)
            
        self.session.race_weekend.qualifying_results = self.final_grid
        
    
        