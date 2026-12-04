cards = input().split()

team_A = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
team_B = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

for i in cards:
    team, player = i.split("-")
    player = int(player)

    if team == "A" and player in team_A:
        team_A.remove(player)
    elif team == "B" and player in team_B:
        team_B.remove(player)

    if len(team_A) < 7 or len(team_B) < 7:
        print("Game was terminated")
        break

print(f"Team A - {len(team_A)}; Team B - {len(team_B)}")