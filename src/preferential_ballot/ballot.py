from pydantic import BaseModel


def run_ballot(subs):
    final_ballot = {}
    num_voters = len(subs)

    # Add first votes
    for sub in subs:
        film = sub["votes"][0]
        final_ballot[film] = final_ballot.get(film, 0) + 1

    if check_winner(final_ballot, num_voters):
        return get_winner(final_ballot)


def add_vote(ballot: dict[str, int], film: str):
    pass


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
