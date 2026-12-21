def migrate(db):
    db.execute("CREATE TABLE team(id INTEGER PRIMARY KEY)")
    db.execute("CREATE TABLE task(team INTEGER NOT NULL REFERENCES team(id), "
               "slot INTEGER NOT NULL, PRIMARY KEY(team,slot))")


def seed(db, teams, tasks):
    if any(type(n) is not int or not 0 <= n <= 100 for n in (teams, tasks)):
        raise ValueError("expected 0 to 100")
    for team in range(1, teams + 1):
        db.execute("INSERT INTO team VALUES (?) ON CONFLICT DO NOTHING", (team,))
        db.executemany("INSERT INTO task VALUES (?,?) ON CONFLICT DO NOTHING",
                       ((team, slot) for slot in range(1, tasks+1)))
