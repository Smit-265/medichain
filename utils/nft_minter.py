import json
import os
from web3 import Web3
from dotenv import load_dotenv
from utils.ipfs_storage import upload_file_to_ipfs

load_dotenv()

SEPOLIA_RPC_URL = os.getenv("SEPOLIA_RPC_URL")
NFT_CONTRACT_ADDRESS = os.getenv("NFT_CONTRACT_ADDRESS")

with open("contract_abi.json", "r") as f:
    CONTRACT_ABI = json.load(f)

web3 = Web3(Web3.HTTPProvider(SEPOLIA_RPC_URL))
contract = web3.eth.contract(address=NFT_CONTRACT_ADDRESS, abi=CONTRACT_ABI)

def create_metadata_file(appointment: dict, wallet_address: str) -> str:
    metadata = {
        "name": f"Appointment with {appointment['doctor']}",
        "description": f"AI-generated medical appointment on {appointment['datetime']}",
        "attributes": [
            {"trait_type": "Doctor", "value": appointment["doctor"]},
            {"trait_type": "Patient", "value": appointment["user"]},
            {"trait_type": "Symptoms", "value": appointment["symptoms"]},
        ]
    }
    path = f"data/{wallet_address}_appointments/metadata_{appointment['datetime'].replace(':', '-')}.json"
    with open(path, "w") as f:
        json.dump(metadata, f, indent=2)
    return path

def mint_nft(to_address, metadata_url, private_key):
    try:
        web3 = Web3(Web3.HTTPProvider(SEPOLIA_RPC_URL))
        account = web3.eth.account.from_key(private_key)

        checksum_to_address = Web3.to_checksum_address(to_address)
        checksum_contract_address = Web3.to_checksum_address(NFT_CONTRACT_ADDRESS)

        contract = web3.eth.contract(address=checksum_contract_address, abi=CONTRACT_ABI)

        # ✅ Ensure metadata_url is prefixed with ipfs://
        if not metadata_url.startswith("ipfs://"):
            metadata_url = f"ipfs://{metadata_url}"

        # ✅ Build the transaction
        txn = contract.functions.mintNFT(checksum_to_address, metadata_url).build_transaction({
            'from': account.address,
            'nonce': web3.eth.get_transaction_count(account.address),
            'gas': 300000,
            'gasPrice': web3.eth.gas_price,
            'chainId': 11155111  # Sepolia
        })

        # ✅ Sign the transaction
        signed_txn = web3.eth.account.sign_transaction(txn, private_key=private_key)

        # ✅ Send the transaction to the network
        tx_hash = web3.eth.send_raw_transaction(signed_txn.raw_transaction)

        # ✅ Return proper tx hash and URL
        tx_hash_hex = tx_hash.hex()

        return {
            "success": True,
            "tx_hash": tx_hash_hex,
            "etherscan_url": f"https://sepolia.etherscan.io/tx/{tx_hash_hex}"
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

