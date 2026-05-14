# Without Singleton — new instance every time

class DatabaseConnection:
    def __init__(self):
        self.connection = "Connected to DB"
        print("New DB connection created!")

# Every call creates a NEW connection — wasteful and inconsistent
db1 = DatabaseConnection()
db2 = DatabaseConnection()

print(db1 is db2)  # False — two separate objects
# Problem: 100 modules each create their own connection