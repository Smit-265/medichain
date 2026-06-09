## 🩺 MediChain - Decentralized AI Medical Assistant & Appointment Booking

MediChain is a decentralized medical assistant and appointment booking system powered by Streamlit, LangChain, IPFS (via Pinata), and MetaMask. It combines AI explanations, secure storage, and decentralized identity using Web3 technologies.

---

## 📁 Project Structure

```
medichain/
├── app.py                  # Streamlit UI and tab navigation
├── data/
│   └── {wallet}_appointments/    # Local per-user appointment storage
│       └── appointment_<timestamp>.json
├── metadata/
│   └── appointment_<cid>.json   # IPFS-metadata files used for NFT minting
├── graph/
│   └── appointment_flow.py      # LangGraph-based appointment logic + Mermaid export
├── utils/
│   ├── appointments.py          # Save/load appointment files
│   ├── ipfs_storage.py          # IPFS upload/download logic via Pinata
│   └── wallet.py                # MetaMask wallet integration
│   └── nft_minter.py            # NFT minting logic
├── agent/
│   └── medical_agent.py         # AI-based medical explanation using LangChain
├── contract_abi.json            # Ethereum contract ABI for minting NFTs
├── .env                         # API keys and sensitive config
├── requirements.txt             # Python dependencies
└── README.md                    # You're reading this
```

> Appointment data and metadata are stored separately:  
> - Raw appointment files in `data/{wallet}_appointments/`  
> - NFT metadata (used in minting) stored in `metadata/`

---

## 🚀 Features

- 🔐 **MetaMask Wallet Login**: Login securely with your crypto wallet.
- 🧠 **AI-Assisted Symptom Analysis**: Enter symptoms, validate and get an AI-generated medical explanation.
- 📅 **Interactive Appointment Flow**: LangGraph-powered logic with conditional branching and visual Mermaid diagram rendering.
- 💾 **Decentralized Storage (IPFS)**: Upload all appointment and NFT metadata to IPFS using Pinata.
- 🖼 **NFT Minting**: Mint your appointment record as an NFT using a deployed smart contract on Sepolia.
- 📂 **Per-Wallet Data Caching**: Local appointment files cached per user.
- ✅ **No Paid APIs Needed**: Built using free infrastructure with privacy-first design.

---

## 🛠️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Smit-265/medichain.git
cd medichain
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create `.env` File

```ini
LANGCHAIN_API_KEY=your_langchain_api_key
TOGETHER_API_KEY=your_together_api_key
PINATA_API_KEY=your_pinata_api_key
PINATA_SECRET_KEY=your_pinata_secret_key
NFT_CONTRACT_ADDRESS=your_contract_address
SEPOLIA_RPC_URL=your_web3_infura_or_alchemy_url
```

> 🔑 Get Pinata API keys at: [https://app.pinata.cloud/keys](https://app.pinata.cloud/keys)

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 📦 Folder Details

```
data/
└── 0xabc...123_appointments/
    ├── appointment_2025-07-30T18-15-20.json
    └── ...

metadata/
└── appointment_bafybeig...cid.json
```

- `data/`: Raw appointment details (used for reference and logs)
- `metadata/`: Cleaned and structured metadata files that get uploaded to IPFS for NFT minting

---

## 🌐 NFT Minting (Sepolia Testnet)

- Each IPFS metadata file is linked to an ERC-721 NFT.
- The contract address is defined in `.env` as `NFT_CONTRACT_ADDRESS`.
- After minting, the NFT token URI points to the IPFS-hosted metadata.
- Minted NFTs appear in the **"NFTs" tab** of the app UI.

---

## 📊 Visual LangGraph Flow

- The **"Flow" tab** renders the current LangGraph logic as a Mermaid diagram.
- Nodes include: `ask_symptoms → validate → [ai_explainer | early_exit] → confirm_save → END`

---

## 🔐 Data Security

- MetaMask is used for wallet-based login — no central login system or passwords.
- Each appointment is stored locally and on IPFS.
- IPFS CIDs ensure tamper-proof integrity.
- App architecture is fully decentralized with no user-tracking or analytics.

---

## 📌 Tech Stack

| Layer        | Technology                     |
|--------------|--------------------------------|
| UI           | Streamlit + JS Eval + MetaMask |
| AI Logic     | LangChain + LangGraph          |
| Storage      | Pinata IPFS                    |
| Web3         | MetaMask + Sepolia             |
| NFT Minting  | Ethereum Smart Contract + Remix|
| Metadata     | ERC721 JSON (IPFS-hosted)      |
| Backend      | Python                         |

---

## 👨‍💻 Maintainer

**Smit Prajapati**  
_Made with ❤️ to explore Web3 + AI + decentralized infra_

---

## 🛡 Disclaimer

This is an educational demo — not for clinical or production use.  
Do **not** store any real patient-identifiable information.

---

## 📄 License

Licensed under the [MIT License](LICENSE).
