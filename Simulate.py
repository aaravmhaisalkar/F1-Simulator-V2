from Weekend import RaceWeekend
from Driver import Driver, DriverState
from Session import Session
from Tracks import TRACKS
from Stats import DRIVERS, TEAMS
from Qualifiying import Qualifiying

roster = []

for racer, stats in DRIVERS.items():
    racer = Driver(str(racer), TEAMS[stats['team']], stats["pace"], stats["consistency"], stats["racecraft"], stats["wet_racing"], stats['team'])
    roster.append(racer)

weekend = RaceWeekend(TRACKS["Spain"], roster)
session = Session(weekend,weather="Rainy")

quali = Qualifiying(session)
quali.pre_quali()
quali.full_qualifiying_simulate()
