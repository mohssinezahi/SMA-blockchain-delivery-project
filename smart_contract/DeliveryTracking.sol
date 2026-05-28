// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DeliveryTracking {

    enum Status {
        Created,
        Assigned,
        PickedUp,
        Delivered,
        Cancelled
    }

    struct Delivery {
        uint id;
        string clientName;
        string pickupAddress;
        string destinationAddress;
        string packageDescription;
        string courierName;
        Status status;
        uint createdAt;
    }

    uint public deliveryCounter;

    mapping(uint => Delivery) public deliveries;
    mapping(uint => string[]) private history;

    event DeliveryCreated(uint deliveryId, string clientName);
    event CourierAssigned(uint deliveryId, string courierName);
    event StatusUpdated(uint deliveryId, Status status);

    function createDelivery(
        string memory _clientName,
        string memory _pickupAddress,
        string memory _destinationAddress,
        string memory _packageDescription
    ) public {

        deliveryCounter++;

        deliveries[deliveryCounter] = Delivery(
            deliveryCounter,
            _clientName,
            _pickupAddress,
            _destinationAddress,
            _packageDescription,
            "",
            Status.Created,
            block.timestamp
        );

        history[deliveryCounter].push("Delivery created");

        emit DeliveryCreated(deliveryCounter, _clientName);
    }

    function assignCourier(
        uint _deliveryId,
        string memory _courierName
    ) public {

        require(
            _deliveryId > 0 &&
            _deliveryId <= deliveryCounter,
            "Delivery does not exist"
        );

        require(
            deliveries[_deliveryId].status == Status.Created,
            "Delivery already assigned"
        );

        deliveries[_deliveryId].courierName = _courierName;
        deliveries[_deliveryId].status = Status.Assigned;

        history[_deliveryId].push("Courier assigned");

        emit CourierAssigned(_deliveryId, _courierName);
        emit StatusUpdated(_deliveryId, Status.Assigned);
    }

    function markPickedUp(uint _deliveryId) public {

        require(
            deliveries[_deliveryId].status == Status.Assigned,
            "Delivery must be assigned first"
        );

        deliveries[_deliveryId].status = Status.PickedUp;

        history[_deliveryId].push("Package picked up");

        emit StatusUpdated(_deliveryId, Status.PickedUp);
    }

    function markDelivered(uint _deliveryId) public {

        require(
            deliveries[_deliveryId].status == Status.PickedUp,
            "Package must be picked up first"
        );

        deliveries[_deliveryId].status = Status.Delivered;

        history[_deliveryId].push("Package delivered");

        emit StatusUpdated(_deliveryId, Status.Delivered);
    }

    function cancelDelivery(uint _deliveryId) public {

        require(
            deliveries[_deliveryId].status != Status.Delivered,
            "Delivered package cannot be cancelled"
        );

        deliveries[_deliveryId].status = Status.Cancelled;

        history[_deliveryId].push("Delivery cancelled");

        emit StatusUpdated(_deliveryId, Status.Cancelled);
    }

    function getHistory(uint _deliveryId)
        public
        view
        returns (string[] memory)
    {
        return history[_deliveryId];
    }
}