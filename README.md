# League Standings Calculator Functions
This repo contains the python file: league_standings_calculator_functions.py
It provides a number of functions that generate a table of standings based on number of wins and losses, as well as head to head wins and strength of victory score (which is the number of combined wins of opponents beaten by a given team), in that order.

## Description
A .csv file can be loaded simply with pandas (an example .csv file is included in this repo based on the LEC Versus event in 2026 (League of Legends)). E.g. pd.read_csv("file.csv"), which contains three columns: Result,Team1,Team2
The "Result" column, contains a 1 or 0. The "Team1" and "Team2" columns contain the team name of a given game in the league.
Once this csv is loaded as a dataframe, the functions in the python script "league_standings_calculator_functions.py" can then be used to generate a pandas dataframe that tabulates the standings of the league honouring number of wins, head to head wins, and strength of victory wins.
Other functions include checking whether a team is within a certain number of the top teams (e.g. top 8 or top 4).
Custom python scripts can also be used to populate a dataframe exhaustively or probabilistically with various outcomes, which then allows the running of the functions to determine the league standings in various iterations to understand statistics like likelihood of being within top 8 for example.

## Installation
A number of libraries will be needed to use this tool. These are outlined in "requirements.txt". These are currently:
NumPy
pandas

## Usage
After installing the necessary libraries outlined in "requirements.txt", the functions can be used simply by using the following command:
from league_standings_calculator_functions import *