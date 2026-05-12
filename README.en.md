# Network3 Edge Node Monitor

[🇩🇪 Deutsch](README.md) · **🇬🇧 English**

Minimal Prometheus exporter + Grafana dashboard for the [Network3](https://network3.io) Edge Node Windows app.

> ⚠️ Network3 talks to its cloud over a **WireGuard tunnel** — there is **no local REST API**. Earnings/points only show on network3.io. This tool monitors **that** the app is up, not **how much** it earns.

## What gets monitored

- ✅ Is `network3.exe` running?
- ✅ Are ports 8080 + 8081 listening?
- ✅ Number of instances
- 💰 Live N3 token price (CoinGecko)
- 📈 Time-series for uptime + price

## Components

| Service                  | Port  | Source                                                |
| ------------------------ | ----- | ----------------------------------------------------- |
| Network3 Node Exporter   | 9657  | this repo (`exporters/network3-exporter.py`)          |
| Network3 Price Exporter  | 9658  | this repo (`exporters/network3-price-exporter.py`)    |

## Installation

### Prerequisites
- Windows 10/11, Python 3.10+
- Network3 Edge Node app installed + running
- Existing Prometheus + Grafana setup

### Setup

```powershell
git clone https://github.com/<USER>/network3-monitor.git
cd network3-monitor
.\scripts\start-network3.bat
```

### Add Prometheus scrape jobs

Append `prometheus/scrape-snippet.yml` to your existing `prometheus.yml` under `scrape_configs:`.

```powershell
curl -X POST http://localhost:9090/-/reload
```

### Import Grafana dashboard

1. Grafana → ➕ → Import → Upload JSON → `grafana/dashboard.json`
2. Pick the Prometheus datasource → Import
3. URL: http://localhost:3000/d/network3-monitor

## Metrics

| Metric                                | Description                                   |
| ------------------------------------- | --------------------------------------------- |
| `network3_process_running`            | 1 if `network3.exe` is running, else 0        |
| `network3_process_count`              | Number of `network3.exe` instances            |
| `network3_port_8080_listening`        | 1 if port 8080 is listening                   |
| `network3_port_8081_listening`        | 1 if port 8081 is listening                   |
| `n3_token_price_usd` / `_eur`         | N3 token spot price (CoinGecko)               |
| `n3_token_price_24h_change_percent`   | 24h change                                    |

## Earnings? → network3.io

The app uses a WireGuard tunnel to its backend. For your points/earnings/wallet, log in at **https://network3.io**.

If Network3 later exposes a local API, the exporter is easy to extend.

## License

MIT — see `LICENSE`.

## Credits

- [Network3](https://network3.io)
- [CoinGecko API](https://www.coingecko.com/api)
- [Prometheus](https://prometheus.io) + [Grafana](https://grafana.com)
