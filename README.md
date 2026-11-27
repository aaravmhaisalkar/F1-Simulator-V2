# F1 Race Simulator - V2

## Overview
A Python-based Formula 1 qualifying simulator built using an object-oriented approach.

## Features
- **Track Configuration:** Includes detailed data for multiple tracks featuring unique sector times, lap counts, track types, and overtaking difficulties.
- **Driver & Team Ratings:** Features custom stats for drivers (pace, consistency, racecraft, wet racing) and constructor ratings that directly influence lap times.
- **Session Management:** Manages track sessions, weather conditions, safety cars (SC/VSC), and race incidents.
- **Qualifying Simulation:** Simulates a full three-stage knockout qualifying format (Q1, Q2, Q3) with progressive track evolution.
- **Tyre & Setup Multipliers:** Incorporates tyre compounds, fuel load effects, and car downforce setups into sector and lap time calculations.
- **Weekend Architecture:** Coordinates tracks, driver rosters, and session phases using structured object-oriented classes.
- **Execution Script:** Runs a complete qualifying session simulation out of the box via a central simulation script.
###### Take a look at [Version 1](https://github.com/aaravmhaisalkar/F1-Simulator-V1) for a even more comprehensive list of features. Many of them are repeated so they aren't mentioned.


## Why I Built This
I built this since I felt that the first version was not written with a proper plan. So, when going into this project, I developed a plan and stuck with it so I could complete a reasonably readable and iterable base for the future. Currently, it only has qualifying, but I do plan on adding race simulations in the far future. 

## How to Run Locally
1. Clone or fork this repository:
   ```bash
   git clone https://github.com/aaravmhaisalkar/F1-Simulator-V2
   ```
2. Navigate to the project folder and run the simulation:
  ```Bash
  python3 Simulate.py
  ```

## Known Limitations / Unfinished Features
- **Race Simulation: Full race and sprint simulations are not yet implemented; current logic focuses primarily on qualifying sessions.**
- **Dynamic Weather: Weather can be set at initialization, but active mid-session weather shifts are limited.**
