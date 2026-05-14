# With Adapter — bridge incompatible interfaces cleanly
class EuropeanSocket:
    def provide_220v(self):
        return "220V power"

class AmericanLaptop:
    def charge(self, socket):
        power = socket.provide_110v()
        print(f"Charging with {power}")

# Adapter wraps EuropeanSocket, speaks AmericanLaptop's language
class SocketAdapter:
    def __init__(self, euro_socket):
        self.euro_socket = euro_socket

    def provide_110v(self):
        raw = self.euro_socket.provide_220v()
        return raw.replace("220V", "110V (converted)")

euro_socket = EuropeanSocket()
adapter = SocketAdapter(euro_socket)
laptop = AmericanLaptop()

laptop.charge(adapter)
# Output: Charging with 110V (converted) power
# Neither original class was modified — new adapter class does the translation