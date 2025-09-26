def main():
    print("*** Election ***")
    voter_count = int(input("Enter a number of voter(s) : "))
    votes = list(map(int, input().split()))

    winner = calculate_winner(votes)
    if len(winner) == 0:
        print("*** No Candidate Wins ***")
    else:
        print(' '.join(str(runner) for runner in winner))


def calculate_winner(ballots):
    runner_votes_count = [0] * 20
    for vote in ballots:
        if 1 <= vote <= 20:
            runner_votes_count[vote - 1] += 1

    highest_vote = max(runner_votes_count)
    if highest_vote == 0:
        return []
    return [index + 1 for index, votes in enumerate(runner_votes_count) if votes == highest_vote]


if __name__ == "__main__":
    main()