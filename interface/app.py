import streamlit as st
import pandas as pd
from web3 import Web3

from abi import CONTRACT_ABI

st.set_page_config(
    page_title="Delivery Blockchain SMA",
    page_icon="📦",
    layout="wide"
)

GANACHE_URL = "http://127.0.0.1:7545"

STATUS_LABELS = {
    0: "Created",
    1: "Assigned",
    2: "PickedUp",
    3: "Delivered",
    4: "Cancelled"
}

st.title("📦 Delivery Blockchain Multi-Agent System")

st.markdown("""
### Gestion intelligente des livraisons avec :
- Système multi-agent
- Blockchain locale Ganache
- Smart Contract Solidity
- Interface Streamlit
""")

if "contract_address" not in st.session_state:
    st.session_state.contract_address = ""

with st.sidebar:
    st.header("⚙️ Configuration Blockchain")

    st.write("RPC Ganache")
    st.code(GANACHE_URL)

    contract_input = st.text_input(
        "Adresse du smart contract",
        value=st.session_state.contract_address,
        placeholder="0x..."
    )

    if st.button("Connecter au contrat"):
        st.session_state.contract_address = contract_input
        st.success("Adresse enregistrée.")

w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

if not w3.is_connected():
    st.error("❌ Ganache n'est pas connecté. Ouvre Ganache puis relance l'application.")
    st.stop()

accounts = w3.eth.accounts

if len(accounts) == 0:
    st.error("❌ Aucun compte Ganache trouvé.")
    st.stop()

account = accounts[0]

st.success(f"✅ Connecté à Ganache : {GANACHE_URL}")
st.info(f"Compte actif : {account}")

if not st.session_state.contract_address:
    st.warning("⚠️ Entre l’adresse du smart contract dans la barre latérale.")
    st.stop()

try:
    contract = w3.eth.contract(
        address=Web3.to_checksum_address(st.session_state.contract_address),
        abi=CONTRACT_ABI
    )

    delivery_counter = contract.functions.deliveryCounter().call()

except Exception:
    st.error("❌ Adresse du contrat invalide ou contrat non compatible.")
    st.warning("Vérifie que tu as copié l’adresse : DeliveryTracking at 0x...")
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Deliveries", delivery_counter)

with col2:
    st.metric("Blockchain", "Ganache")

with col3:
    st.metric("Contract", st.session_state.contract_address[:10] + "...")

st.divider()

left, right = st.columns([2, 1])

with left:
    st.subheader("📦 Nouvelle livraison")

    client = st.text_input("Nom du client", "Jack")
    pickup = st.text_input("Adresse de départ", "Fes Centre")
    destination = st.text_input("Adresse de destination", "Fes Saiss")
    package = st.text_input("Description du colis", "Laptop package")
    courier = st.text_input("Nom du livreur", "Amine")

    if st.button("Créer la livraison sur blockchain"):
        try:
            tx_hash = contract.functions.createDelivery(
                client,
                pickup,
                destination,
                package
            ).transact({"from": account})

            receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

            st.success("✅ Livraison créée sur la blockchain.")
            st.code(receipt.transactionHash.hex())

            st.rerun()

        except Exception as e:
            st.error("Erreur lors de la création de la livraison.")
            st.code(str(e))

with right:
    st.subheader("🚚 Actions des agents")

    if delivery_counter == 0:
        st.warning("Crée d’abord une livraison.")
    else:
        delivery_id = st.number_input(
            "ID Livraison",
            min_value=1,
            max_value=int(delivery_counter),
            value=int(delivery_counter),
            step=1
        )

        if st.button("Assigner le livreur"):
            try:
                tx_hash = contract.functions.assignCourier(
                    int(delivery_id),
                    courier
                ).transact({"from": account})

                receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

                st.success("✅ Livreur assigné sur blockchain.")
                st.code(receipt.transactionHash.hex())

                st.rerun()

            except Exception as e:
                st.error("Impossible d’assigner le livreur.")
                st.code(str(e))

        if st.button("Marquer comme récupéré"):
            try:
                tx_hash = contract.functions.markPickedUp(
                    int(delivery_id)
                ).transact({"from": account})

                receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

                st.success("✅ Colis marqué comme récupéré.")
                st.code(receipt.transactionHash.hex())

                st.rerun()

            except Exception as e:
                st.error("Impossible de marquer le colis comme récupéré.")
                st.code(str(e))

        if st.button("Confirmer la livraison"):
            try:
                tx_hash = contract.functions.markDelivered(
                    int(delivery_id)
                ).transact({"from": account})

                receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

                st.success("✅ Livraison confirmée.")
                st.code(receipt.transactionHash.hex())

                st.rerun()

            except Exception as e:
                st.error("Impossible de confirmer la livraison.")
                st.code(str(e))

st.divider()

st.subheader("📊 Données blockchain")

if delivery_counter > 0:
    selected_id = st.selectbox(
        "Choisir une livraison",
        options=list(range(1, int(delivery_counter) + 1)),
        index=int(delivery_counter) - 1
    )

    delivery = contract.functions.deliveries(int(selected_id)).call()
    history = contract.functions.getHistory(int(selected_id)).call()

    status_text = STATUS_LABELS.get(delivery[6], "Unknown")

    st.metric("État actuel", status_text)

    df = pd.DataFrame({
        "Champ": [
            "ID",
            "Client",
            "Adresse départ",
            "Adresse destination",
            "Colis",
            "Livreur",
            "État",
            "Timestamp blockchain"
        ],
        "Valeur": [
            delivery[0],
            delivery[1],
            delivery[2],
            delivery[3],
            delivery[4],
            delivery[5],
            status_text,
            delivery[7]
        ]
    })

    st.dataframe(df, use_container_width=True)

    st.subheader("🧾 Historique blockchain")

    for item in history:
        st.success(item)

else:
    st.info("Aucune livraison enregistrée pour le moment.")

st.divider()

st.subheader("🏗️ Architecture du système")

st.markdown("""
```text
Utilisateur
    ↓
Interface Streamlit
    ↓
Agents : Client / Planification / Livreur / Suivi
    ↓
Web3.py
    ↓
Ganache Blockchain locale
    ↓
Smart Contract DeliveryTracking""")