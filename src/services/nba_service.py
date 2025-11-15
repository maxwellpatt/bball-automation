"""
NBA API Service for fetching game scores and player stats
"""
from datetime import datetime, timedelta
from nba_api.live.nba.endpoints import scoreboard
from nba_api.stats.endpoints import boxscoretraditionalv2
import time


class NBAService:
    """Service to fetch NBA game data and statistics"""

    def __init__(self):
        """Initialize NBA Service"""
        pass

    def get_previous_day_games(self):
        """
        Fetch all games from the previous day

        Returns:
            list: List of game data dictionaries
        """
        try:
            # Get yesterday's date
            yesterday = datetime.now() - timedelta(days=1)

            # Fetch scoreboard
            board = scoreboard.ScoreBoard()
            games = board.games.get_dict()

            if not games:
                return []

            game_data = []

            for game in games:
                # Extract basic game info
                game_info = {
                    'game_id': game.get('gameId'),
                    'game_status': game.get('gameStatusText'),
                    'home_team': {
                        'name': game.get('homeTeam', {}).get('teamName'),
                        'city': game.get('homeTeam', {}).get('teamCity'),
                        'tricode': game.get('homeTeam', {}).get('teamTricode'),
                        'score': game.get('homeTeam', {}).get('score'),
                        'wins': game.get('homeTeam', {}).get('wins'),
                        'losses': game.get('homeTeam', {}).get('losses'),
                    },
                    'away_team': {
                        'name': game.get('awayTeam', {}).get('teamName'),
                        'city': game.get('awayTeam', {}).get('teamCity'),
                        'tricode': game.get('awayTeam', {}).get('teamTricode'),
                        'score': game.get('awayTeam', {}).get('score'),
                        'wins': game.get('awayTeam', {}).get('wins'),
                        'losses': game.get('awayTeam', {}).get('losses'),
                    }
                }

                # Get top performers for completed games
                if game_info['game_status'] == 'Final':
                    try:
                        top_performers = self._get_top_performers(game_info['game_id'])
                        game_info['top_performers'] = top_performers
                        # Small delay to avoid rate limiting
                        time.sleep(0.5)
                    except Exception as e:
                        print(f"Error fetching top performers for game {game_info['game_id']}: {e}")
                        game_info['top_performers'] = None

                game_data.append(game_info)

            return game_data

        except Exception as e:
            print(f"Error fetching NBA games: {e}")
            return []

    def _get_top_performers(self, game_id):
        """
        Get top performers from a game

        Args:
            game_id (str): NBA game ID

        Returns:
            dict: Top performers for home and away teams
        """
        try:
            # Fetch box score
            box_score = boxscoretraditionalv2.BoxScoreTraditionalV2(game_id=game_id)
            player_stats = box_score.player_stats.get_dict()

            if not player_stats or 'data' not in player_stats:
                return None

            # Get headers and data
            headers = player_stats['headers']
            data = player_stats['data']

            # Find column indices
            team_id_idx = headers.index('TEAM_ID')
            player_name_idx = headers.index('PLAYER_NAME')
            pts_idx = headers.index('PTS')
            reb_idx = headers.index('REB')
            ast_idx = headers.index('AST')
            min_idx = headers.index('MIN')

            # Organize by team
            team_stats = {}
            for player_data in data:
                if player_data[min_idx] is None or player_data[min_idx] == '0:00':
                    continue  # Skip players who didn't play

                team_id = player_data[team_id_idx]

                if team_id not in team_stats:
                    team_stats[team_id] = []

                team_stats[team_id].append({
                    'name': player_data[player_name_idx],
                    'points': player_data[pts_idx] or 0,
                    'rebounds': player_data[reb_idx] or 0,
                    'assists': player_data[ast_idx] or 0,
                    'minutes': player_data[min_idx]
                })

            # Get top scorer for each team
            top_performers = {}
            for team_id, players in team_stats.items():
                # Sort by points
                top_scorer = max(players, key=lambda x: x['points'])
                top_performers[team_id] = top_scorer

            return top_performers

        except Exception as e:
            print(f"Error getting top performers: {e}")
            return None

    def format_game_summary(self, games):
        """
        Format games into a readable summary

        Args:
            games (list): List of game data

        Returns:
            str: Formatted summary
        """
        if not games:
            return "No games were played yesterday."

        summary = []
        for game in games:
            home = game['home_team']
            away = game['away_team']

            game_line = f"{away['city']} {away['name']} ({away['wins']}-{away['losses']}) "
            game_line += f"{away['score']} @ "
            game_line += f"{home['city']} {home['name']} ({home['wins']}-{home['losses']}) "
            game_line += f"{home['score']} - {game['game_status']}"

            summary.append(game_line)

            # Add top performers if available
            if game.get('top_performers'):
                for team_id, performer in game['top_performers'].items():
                    summary.append(f"  Top: {performer['name']} - {performer['points']} PTS, "
                                   f"{performer['rebounds']} REB, {performer['assists']} AST")

        return "\n".join(summary)
