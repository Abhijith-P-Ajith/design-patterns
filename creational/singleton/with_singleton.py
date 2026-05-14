# With Singleton — one shared instance

class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = "Connected to DB"
            print("DB connection created once!")
        return cls._instance

# Both variables point to the SAME object
db1 = DatabaseConnection()
db2 = DatabaseConnection()

print(db1 is db2)  # True — same instance
# Benefit: one connection shared across the whole app