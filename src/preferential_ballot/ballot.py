from multiprocessing import log_to_stderr
import math
from pydantic import BaseModel


def run_ballot(subs):
    ballot = {}
    losers = []
    num_voters = len(subs)

    rank = 0
    # Add first votes
    while not check_winner(ballot, num_voters):
        for sub in subs:
            film = get_next_film(sub["votes"], rank, losers)
            if film is not None:
                ballot[film] = ballot.get(film, 0) + 1

        if check_winner(ballot, num_voters):
            break

        rank += 1

        # eliminate lowest
        loser = who_to_elim(ballot)
        losers.append(loser)

    return get_winner(ballot)


def get_next_film(votes, starting_rank=0, losers=[]):
    clipped_votes = votes[starting_rank:]
    for film in clipped_votes:
        if film not in losers:
            return film
    return None


def who_to_elim(ballot: dict[str, int]):
    min_val = math.inf
    loser = ""
    for k, v in ballot.items():
        if v <= min_val:
            min_val = v
            loser = k
    return loser


def get_winner(ballot: dict[str, int]):
    """Gets the key with the highest value"""
    max_val = 0
    winner = ""
    for k, v in ballot.items():
        if v >= max_val:
            max_val = v
            winner = k

    return winner


def check_winner(ballot, num_voters) -> bool:
    """Check if there's a film with more than 50% of of the votes"""
    halfway = num_voters / 2
    return any([val >= halfway for val in ballot.values()])


class Submission(BaseModel):
    name: str
    votes: list[str]


class PreferentialBallot:
    def __init__(self, votes):
        pass
