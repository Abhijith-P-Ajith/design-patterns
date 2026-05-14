# Without Adapter — forced to rewrite or duplicate code

class EuropeanSocket:
    def provide_220v(self):
        return "220V power"

class AmericanLaptop:
    def charge(self, socket):
        # Expects a method called provide_110v — crashes with EuropeanSocket
        power = socket.provide_110v()
        print(f"Charging with {power}")

euro_socket = EuropeanSocket()
laptop = AmericanLaptop()

# This crashes — AttributeError: 'EuropeanSocket' has no 'provide_110v'
laptop.charge(euro_socket)
# "Solution": rewrite EuropeanSocket or AmericanLaptop — both bad