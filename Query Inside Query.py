#Consider that you are part of the Data Analytics team of the Mavericks Cricket Team. A database is provided to you that consists of all the details and statistics of the team. For analyzing the data of the Player_Match table, perform the following tasks to showcase an example of a subquery.
import sqlite3
# Connect to the database
conn = sqlite3.connect('database.sqlite')
# Create a cursor object
cursor = conn.cursor()
# Execute a query with a subquery
query = '''
SELECT
    Player_Id,
    Match_Id,
    (SELECT COALESCE(SUM(Runs_Scored), 0)
        FROM Batsman_Scored bs
        JOIN Ball_by_Ball bbb ON bs.Match_Id = bbb.Match_Id 
        AND bs.Over_Id = bbb.Over_Id 
        AND bs.Ball_Id = bbb.Ball_Id 
        AND bs.Innings_No = bbb.Innings_No
        WHERE bbb.Striker = pm.Player_Id AND bbb.Match_Id = pm.Match_Id) AS TotalRuns
FROM Player_Match pm
'''
cursor.execute(query)
# Fetch all results
results = cursor.fetchall()
# Print the results
for row in results:
    print(f"PlayerID: {row[0]}, MatchId: {row[1]}, TotalRuns: {row[2]}")
# Close the connection
conn.close()
