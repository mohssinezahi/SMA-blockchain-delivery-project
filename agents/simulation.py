class Delivery:
    def __init__(self, client_name, pickup_address, destination_address, package_description):
        self.client_name = client_name
        self.pickup_address = pickup_address
        self.destination_address = destination_address
        self.package_description = package_description
        self.courier_name = None
        self.status = "Created"
        self.history = ["Delivery created"]


class ClientAgent:
    def create_delivery(self):
        print("[ClientAgent] Creating a new delivery request...")
        return Delivery(
            "Jack",
            "Fes Centre",
            "Fes Saiss",
            "Laptop package"
        )


class PlanningAgent:
    def assign_courier(self, delivery, couriers):
        print("[PlanningAgent] Searching for an available courier...")

        for courier in couriers:
            if courier.available:
                delivery.courier_name = courier.name
                delivery.status = "Assigned"
                delivery.history.append("Courier assigned")
                courier.available = False
                print(f"[PlanningAgent] Courier {courier.name} assigned.")
                return delivery

        print("[PlanningAgent] No courier available.")
        return delivery


class CourierAgent:
    def __init__(self, name, available=True):
        self.name = name
        self.available = available

    def accept_delivery(self, delivery):
        print(f"[CourierAgent] {self.name} accepts the delivery.")
        return True


class TrackingAgent:
    def mark_picked_up(self, delivery):
        print("[TrackingAgent] Package picked up.")
        delivery.status = "PickedUp"
        delivery.history.append("Package picked up")

    def mark_delivered(self, delivery):
        print("[TrackingAgent] Package delivered.")
        delivery.status = "Delivered"
        delivery.history.append("Package delivered")


def display_delivery(delivery):
    print("\n===== DELIVERY STATE =====")
    print(f"Client: {delivery.client_name}")
    print(f"Pickup: {delivery.pickup_address}")
    print(f"Destination: {delivery.destination_address}")
    print(f"Package: {delivery.package_description}")
    print(f"Courier: {delivery.courier_name}")
    print(f"Status: {delivery.status}")

    print("\nHistory:")
    for step in delivery.history:
        print(f"- {step}")
    print("==========================\n")


client_agent = ClientAgent()
planning_agent = PlanningAgent()
tracking_agent = TrackingAgent()

couriers = [
    CourierAgent("Amine", available=True),
    CourierAgent("Yassine", available=True),
    CourierAgent("Sara", available=False)
]

delivery = client_agent.create_delivery()
display_delivery(delivery)

delivery = planning_agent.assign_courier(delivery, couriers)

for courier in couriers:
    if courier.name == delivery.courier_name:
        courier.accept_delivery(delivery)

display_delivery(delivery)

tracking_agent.mark_picked_up(delivery)
display_delivery(delivery)

tracking_agent.mark_delivered(delivery)
display_delivery(delivery)

print("Simulation completed successfully.")