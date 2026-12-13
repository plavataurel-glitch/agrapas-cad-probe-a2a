# AgraPAS CAD Probe A2A

Headless OpenCASCADE `.STEP` / `.STP` CAD inspection API & MCP server built for AI-to-AI (`x402` USDC on Base Mainnet) and B2B engineering workflows.

- **Production Base URL:** `https://cad.agrapas.com`
- **MCP Endpoint:** `https://cad.agrapas.com/mcp`
- **Free Monthly Demo Endpoint:** `https://cad.agrapas.com/demo/inspect` (1 free inspection per IP per month)
- **LLM & Agent Discovery:** `https://cad.agrapas.com/llms.txt`
- **Interactive API Docs:** `https://cad.agrapas.com/docs`
- **Health & Live Pricing:** `https://cad.agrapas.com/health`

---

## Overview

AgraPAS CAD Probe A2A provides deterministic OpenCASCADE geometry inspection, feature extraction, manufacturability (DFM) checks, and 4-view orthogonal/isometric rendering over REST and Model Context Protocol (MCP).

- **Zero-Retention RAM Processing:** Uploaded `.step` and `.stp` files are processed strictly in memory and never stored on disk.
- **Free Monthly Trial:** Every IP address gets **1 free inspection per calendar month** via `POST /demo/inspect`.
- **Pay-Per-Call Billing (`x402`):** Once the monthly free demo quota is reached—or when calling any `/v1/*` endpoint—the server responds with HTTP `402 Payment Required` for seamless Base Mainnet USDC settlement (or accepts a valid `X-API-Key` for B2B accounts).

---

## Endpoints & Pricing

| Endpoint | Method | Price (USD / USDC on Base) | Description |
| :--- | :--- | :--- | :--- |
| `/demo/inspect` | `POST` | **Free (1 / IP / month)** | Basic `.STEP`/`.STP` geometry inspection (returns HTTP `402` on subsequent monthly calls) |
| `/v1/inspect-basic` | `POST` | `$0.05` | Bounding box, volume, surface area, center of mass, and topology counts |
| `/v1/extract-features` | `POST` | `$0.15` | Cylindrical holes, fillets/radii, planar faces, and geometric feature breakdown |
| `/v1/check-dfm` | `POST` | `$0.35` | Automated Design for Manufacturability (DFM) analysis (wall thickness, draft, small radii) |
| `/v1/render-views` | `POST` | `$0.10` | Headless 4-view PNG rendering (Top, Front, Right, Isometric) |
| `/mcp` | `POST` / `GET` | Per-tool `x402` | Model Context Protocol server endpoint for AI agents |
| `/llms.txt` | `GET` | Free | Machine-readable service manifest for LLM agents |
| `/health` | `GET` | Free | Live service status, network mode (`base`), demo quota rules, and USD pricing |

---

## Quickstart (Python Demo Client)

No third-party dependencies are required—`demo_client.py` uses only the Python standard library.

```bash
python demo_client.py path/to/part.step
