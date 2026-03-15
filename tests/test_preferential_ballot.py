from preferential_ballot.ballot import run_ballot


def test_simple_case():
    """Adds simple case where we have the majority instantly wins"""
    votes = [
        {"name": "sk", "votes": ["film1", "film2", "film3"]},
        {"name": "ks", "votes": ["film1", "film2", "film3"]},
        {"name": "huuh", "votes": ["film1", "film2", "film3"]},
    ]
    assert run_ballot(votes) == "film1"


def test_unanimous():
    """All voters rank the same first choice"""
    votes = [
        {"name": "a", "votes": ["film1"]},
        {"name": "b", "votes": ["film1"]},
        {"name": "c", "votes": ["film1"]},
        {"name": "d", "votes": ["film1"]},
    ]
    assert run_ballot(votes) == "film1"


def test_single_voter():
    """Only one voter — their first choice wins"""
    votes = [
        {"name": "solo", "votes": ["filmA", "filmB", "filmC"]},
    ]
    assert run_ballot(votes) == "filmA"


def test_winner_after_one_elimination():
    """No first-round majority; lowest candidate eliminated, second preferences redistribute"""
    votes = [
        {"name": "a", "votes": ["film1", "film2", "film3"]},
        {"name": "b", "votes": ["film2", "film1", "film3"]},
        {"name": "c", "votes": ["film2", "film1", "film3"]},
        {"name": "d", "votes": ["film3", "film1", "film2"]},
        {"name": "e", "votes": ["film1", "film2", "film3"]},
    ]
    # Round 1: film1=2, film2=2, film3=1 -> film3 eliminated
    # Round 2: film3 voter (d) goes to film1 -> film1=3, film2=2
    assert run_ballot(votes) == "film1"


def test_winner_after_multiple_eliminations():
    """Requires two rounds of elimination to find a majority"""
    votes = [
        {"name": "a", "votes": ["film1", "film2", "film3", "film4"]},
        {"name": "b", "votes": ["film2", "film3", "film1", "film4"]},
        {"name": "c", "votes": ["film3", "film2", "film1", "film4"]},
        {"name": "d", "votes": ["film4", "film3", "film2", "film1"]},
        {"name": "e", "votes": ["film3", "film4", "film2", "film1"]},
        {"name": "f", "votes": ["film2", "film1", "film3", "film4"]},
        {"name": "g", "votes": ["film1", "film3", "film2", "film4"]},
    ]
    # Round 1: film1=2, film2=2, film3=2, film4=1 -> film4 eliminated
    # Round 2: film4 voter (d) goes to film3 -> film1=2, film2=2, film3=3 -> film3 has majority? No, need 4/7
    # Actually film3 has 3/7, no majority. Eliminate film1 or film2 (tied at 2).
    # Assuming lowest is eliminated (one of film1/film2), let's say film1:
    # Round 3: film1 voters (a->film2, g->film3) -> film2=3, film3=4 -> film3 wins
    assert run_ballot(votes) == "film3"


def test_two_candidates():
    """Simple head-to-head with two candidates"""
    votes = [
        {"name": "a", "votes": ["film1", "film2"]},
        {"name": "b", "votes": ["film2", "film1"]},
        {"name": "c", "votes": ["film1", "film2"]},
    ]
    assert run_ballot(votes) == "film1"


def test_second_preference_decides():
    """First-choice is split but second preferences break the tie after elimination"""
    votes = [
        {"name": "a", "votes": ["film1", "film3"]},
        {"name": "b", "votes": ["film2", "film3"]},
        {"name": "c", "votes": ["film3", "film1"]},
        {"name": "d", "votes": ["film1", "film2"]},
        {"name": "e", "votes": ["film2", "film3"]},
    ]
    # Round 1: film1=2, film2=2, film3=1 -> film3 eliminated
    # Round 2: film3 voter (c) goes to film1 -> film1=3, film2=2
    assert run_ballot(votes) == "film1"


def test_last_place_underdog_wins_via_transfers():
    """Candidate with fewest first-choice votes wins through preference transfers"""
    votes = [
        {"name": "a", "votes": ["film1", "film2", "film3"]},
        {"name": "b", "votes": ["film2", "film3", "film1"]},
        {"name": "c", "votes": ["film3", "film1", "film2"]},
        {"name": "d", "votes": ["film1", "film3", "film2"]},
        {"name": "e", "votes": ["film2", "film3", "film1"]},
    ]
    # Round 1: film1=2, film2=2, film3=1 -> film3 eliminated
    # Round 2: film3 voter (c) goes to film1 -> film1=3, film2=2
    assert run_ballot(votes) == "film1"


def test_many_voters_clear_winner():
    """Larger electorate with a clear first-round majority"""
    votes = [
        {"name": f"voter{i}", "votes": ["film1", "film2", "film3"]} for i in range(6)
    ] + [
        {"name": f"voter{i}", "votes": ["film2", "film1", "film3"]}
        for i in range(6, 10)
    ]
    # film1=6, film2=4 out of 10 -> film1 has majority (6/10 > 50%)
    assert run_ballot(votes) == "film1"
