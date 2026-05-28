CONTRACT_ABI = [
    {
        "inputs": [
            {"internalType": "string", "name": "_clientName", "type": "string"},
            {"internalType": "string", "name": "_pickupAddress", "type": "string"},
            {"internalType": "string", "name": "_destinationAddress", "type": "string"},
            {"internalType": "string", "name": "_packageDescription", "type": "string"}
        ],
        "name": "createDelivery",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "_deliveryId", "type": "uint256"},
            {"internalType": "string", "name": "_courierName", "type": "string"}
        ],
        "name": "assignCourier",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "_deliveryId", "type": "uint256"}
        ],
        "name": "markPickedUp",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "_deliveryId", "type": "uint256"}
        ],
        "name": "markDelivered",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "_deliveryId", "type": "uint256"}
        ],
        "name": "getHistory",
        "outputs": [
            {"internalType": "string[]", "name": "", "type": "string[]"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "deliveryCounter",
        "outputs": [
            {"internalType": "uint256", "name": "", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "", "type": "uint256"}
        ],
        "name": "deliveries",
        "outputs": [
            {"internalType": "uint256", "name": "id", "type": "uint256"},
            {"internalType": "string", "name": "clientName", "type": "string"},
            {"internalType": "string", "name": "pickupAddress", "type": "string"},
            {"internalType": "string", "name": "destinationAddress", "type": "string"},
            {"internalType": "string", "name": "packageDescription", "type": "string"},
            {"internalType": "string", "name": "courierName", "type": "string"},
            {"internalType": "uint8", "name": "status", "type": "uint8"},
            {"internalType": "uint256", "name": "createdAt", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    }
]