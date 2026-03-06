import pandas as pd
import numpy as np

def generate_standings(game_results_dataframe: pd.DataFrame, number_of_games_per_team: int) -> pd.DataFrame:
    '''
    Load a pd.DataFrame containing all the results of a given tournament in order or Result, Team1, Team2 and generate a standings table taking into account head to head (H2H) wins and the strength of victory (SoV) metric too.

    Parameters
    ----------
    game_results_dataframe: pd.DataFrame
        The pd.DataFrame containing the "Result", "Team1", and "Team2" columns
    number_of_games_per_team: int
        The number_of_games_per_team variable is used to calculate the winning percentage of the opponents beaten by each team for the strength of victory metric

    Returns
    -------
    A pandas.DataFrame containing the standings of the league based on the results of the given games in the "game_results_dataframe" variable
    '''
    # loading the game results csv file
    game_results = game_results_dataframe
    
    # calculating the game result for the team in column: Team2
    game_results["Result2"] = np.zeros(len(game_results))
    game_results["Result2"] = np.where(game_results["Result"] == 0, 1, game_results["Result2"])
    
    # setting up column "Winner" containing the winner of the game
    game_results["Winner"] = np.empty(len(game_results))
    game_results["Winner"] = np.where(game_results["Result"] == 1, game_results["Team1"], game_results["Winner"])
    game_results["Winner"] = np.where(game_results["Result"] == 0, game_results["Team2"], game_results["Winner"])
    
    # setting up column "Loser" containing the loser of the game
    game_results["Loser"] = np.empty(len(game_results))
    game_results["Loser"] = np.where(game_results["Result"] == 0, game_results["Team1"], game_results["Loser"])
    game_results["Loser"] = np.where(game_results["Result"] == 1, game_results["Team2"], game_results["Loser"])
    
    # showing the resulting table

    # creating the df_teams table with the team names
    df_teams = pd.DataFrame({"Team":
                             pd.unique(game_results[["Team1", "Team2"]].values.ravel()).tolist()})
    
    # calculating the number of wins and losses for each team and adding them to the df_teams table
    df_teams["Wins"] = np.zeros(len(df_teams))
    df_teams["Losses"] = np.zeros(len(df_teams))
    for iter_team in df_teams["Team"]:
        #print(day_10_results["Winner"][day_10_results["Winner"]==i].count())
        df_teams.loc[df_teams["Team"]==iter_team, "Wins"] = game_results["Winner"][game_results["Winner"]==iter_team].count()
        df_teams.loc[df_teams["Team"]==iter_team, "Losses"] = game_results["Loser"][game_results["Loser"]==iter_team].count()

    # calculating the number of wins and losses for each team and adding them to the df_teams table
    df_teams["Wins of Opponents Won Against"] = np.zeros(len(df_teams))
    df_teams["Losses of Opponents Won Against"] = np.zeros(len(df_teams))
    df_teams["Win Percentage of Opponents Won Against"] = np.zeros(len(df_teams))
    
    for iter_team in df_teams["Team"]:
        wins = 0
        losses = 0
        
        # calculating strength of victory
        #for given team, check the games table for the cases where the given team has won. From that table look up the number of wins and losses of each team the given team has won against. Sum all these numbers giving the "Wins of Opponents Won Against" and "Losses of Opponents Won Against"
        for iter_losing_team_vs_winner in game_results[game_results["Winner"]==iter_team]["Loser"]:
            wins = wins + df_teams[df_teams["Team"] == iter_losing_team_vs_winner]["Wins"].sum()
            losses = losses + df_teams[df_teams["Team"] == iter_losing_team_vs_winner]["Losses"].sum()
        df_teams.loc[df_teams["Team"]==iter_team, "Win Percentage of Opponents Won Against"] = wins/(number_of_games_per_team * len(game_results[game_results["Winner"]==iter_team]["Loser"]))
        df_teams.loc[df_teams["Team"]==iter_team, "Wins of Opponents Won Against"] = wins
        df_teams.loc[df_teams["Team"]==iter_team, "Losses of Opponents Won Against"] = losses
        del wins
        del losses
    
    # sort the final standings table by "Wins of Opponents Won Against"
    df_teams = df_teams.sort_values(["Wins", "Wins of Opponents Won Against"], ascending = [False, False]).reset_index().drop(["index"], axis = 1)

    # calculating head to head wins
    df_teams["Head to Head Wins"] = np.zeros(len(df_teams))
    
    for iter_win_count in range(int(np.max(df_teams["Wins"]))):
        #display(df_teams[df_teams["Wins"]==i+1])
        
        for iter_team_with_win_count in df_teams[df_teams["Wins"]==iter_win_count+1]["Team"]:
            # going through all the teams with the same number of wins --> Filter the results dataframe by one team at a time as winner, with all the losers with the same total number of wins, and count how many instances. This gives the head to head wins, i.e. wins against other teams with the same number of total wins.
            df_teams.loc[df_teams["Team"] == iter_team_with_win_count, "Head to Head Wins"] = len(game_results[(game_results["Winner"] == iter_team_with_win_count) & (game_results["Loser"].isin(list(df_teams[df_teams["Wins"] == iter_win_count+1]["Team"])))])
    
    # sort the final standings table by "Wins of Opponents Won Against"
    #df_teams = df_teams.sort_values(["Wins", "Head to Head Wins", "Wins of Opponents Won Against"], ascending = [False, False, False]).reset_index().drop(["index"], axis = 1)
    df_teams = df_teams.sort_values(["Wins", "Head to Head Wins", "Win Percentage of Opponents Won Against"], ascending = [False, False, False]).reset_index().drop(["index"], axis = 1)

    # the output of the function
    return(df_teams)

def is_in_top_x_in_sorted_table(standings_dataframe: pd.DataFrame, team_to_check_status: str, top_x: int) -> bool:
    '''
    Load in an existing standings pd.DataFrame that contains column "Team" and is already sorted based on the necessary metrics going from best at the top to worst at the bottom. This then gives a boolean output of "True" or "False" on whether the team is in the top_x of the standings. This can be adjusted through an integer input. E.g. top_x = 4 checks 
    if the team_to_check_status is in the top 4 of the league standings.

    Parameters
    ----------
    standings_dataframe: pd.DataFrame
        Dataframe that is sorted best to worst team from top to bottom based on required metrics, containing a column with string name "Team"
    team_to_check_status: str
        String of the team one wants to check the standings of (whether they are in the top_x of teams in the league, where top_x is defined below
    top_x: int
        Integer value that defines whether someone wants to determine if the team in question is within the top 3, top 4, or top x teams in the league standings

    Returns
    -------
    A boolean value of "True" or "False" based on whether the team is in the specified portion of the standings or not. 
    '''
    return(team_to_check_status in standings_dataframe["Team"].head(top_x).values)