import copy

class DeliveryAddress:

    def __init__(self, city: str, street: str, building_number: int):

        self.city = city
        self.street = street
        self.building_number = building_number

    def GetFullAddress(self) -> str:

        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:

    def __init__(self, trackingCode: str, description: str,weight: float, deliveryFee: float,destination: DeliveryAddress):

        self._trackingCode = trackingCode
        self.Description = description
        self.Weight = weight
        self._deliveryFee = deliveryFee
        self.Destination = destination

    @property
    def TrackingCode(self) -> str:
        return self._trackingCode

    @property
    def Description(self) -> str:
        return self._description

    @Description.setter
    def Description(self, value: str):

        if isinstance(value, str) and value.strip():
            self._description = value
        else:
            raise ValueError("Invalid Description")

    @property
    def Weight(self) -> float:
        return self._weight

    @Weight.setter
    def Weight(self, value: float):

        if isinstance(value, (int, float)) and value > 0:
            self._weight = value
        else:
            raise ValueError("Weight must be greater than zero")

    @property
    def DeliveryFee(self) -> float:
        return self._deliveryFee

    @property
    def Destination(self) -> DeliveryAddress:
        return self._destination

    @Destination.setter
    def Destination(self, value: DeliveryAddress):

        if isinstance(value, DeliveryAddress):
            self._destination = value
        else:
            raise TypeError("Invalid Destination")

    @property
    def EstimatedCost(self) -> float:

        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee: float):

        if isinstance(newFee, (int, float)) and newFee > 0:
            self._deliveryFee = newFee

    def PrintShipment(self):

        print(f"Tracking Code: {self.TrackingCode}")
        print(f"Description: {self.Description}")
        print(f"Weight: {self.Weight} KG")
        print(f"Delivery Fee: {self.DeliveryFee} EGP")

        print(
            f"Destination: {self.Destination.GetFullAddress()}"
        )

        print(f"Estimated Cost: {self.EstimatedCost} EGP")

class DeliveryCenter:

    def __init__(self):

        self.__shipments = [None] * 10

    def __getitem__(self, index: int):

        if isinstance(index, int) and 0 <= index < 10:
            return self.__shipments[index]

        return None

    def __setitem__(self, index: int, shipment: Shipment):

        if (isinstance(index, int) and 0 <= index < 10
                and isinstance(shipment, Shipment)):

            self.__shipments[index] = shipment

    def AddShipment(self, shipment: Shipment) -> bool:

        for i in range(10):

            if self.__shipments[i] is None:

                self.__shipments[i] = shipment
                return True

        return False

def main():

    delivery_center = DeliveryCenter()

    for i in range(3):

        print(f"\nEnter Shipment {i + 1} Data")
        tracking_code = input("Tracking Code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        delivery_fee = float(input("Delivery Fee: "))
        city = input("City: ")
        street = input("Street: ")
        building_number = int(input("Building Number: "))

        address = DeliveryAddress(
            city,
            street,
            building_number
        )

        shipment = Shipment(
            tracking_code,
            description,
            weight,
            delivery_fee,
            address
        )

        if delivery_center.AddShipment(shipment):

            print("\nShipment added successfully.")

        else:

            print("\nDelivery Center is full.")

    print("\n========== All Shipments ==========")

    for i in range(3):

        print("\n--- Shipment", i + 1, "---")

        delivery_center[i].PrintShipment()

    search_code = input(
        "\nEnter a tracking code to search: "
    )

    found_shipment = None

    for i in range(3):

        shipment = delivery_center[i]

        if shipment is not None:

            if shipment.TrackingCode == search_code:

                found_shipment = shipment
                break

    if found_shipment is not None:

        print(
            f"Shipment found: "
            f"{found_shipment.TrackingCode} - "
            f"{found_shipment.Description}"
        )

    else:

        print("Shipment not found.")

    print("\n========== Copy Behavior ==========")

    address1 = DeliveryAddress(
        "Cairo",
        "Tahrir Street",
        15
    )

    address2 = copy.copy(address1)

    address2.city = "Monofia"
    address2.streer ="Ashmoun"

    print("Original Address:")
    print(address1.GetFullAddress())

    print("The Updated Address:")
    print(address2.GetFullAddress())

if __name__ == "__main__":

    main()