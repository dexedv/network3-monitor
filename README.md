# Network3 Edge Node Monitor

**🇩🇪 Deutsch** · [🇬🇧 English](README.en.md)

Minimal-Prometheus-Exporter + Grafana-Dashboard für die [Network3](https://network3.io) Edge-Node Windows-App.

> ⚠️ Network3 spricht über einen **WireGuard-Tunnel** mit der Cloud — es gibt **kein lokales REST-API**. Earnings/Points sind nur auf network3.io sichtbar. Dieses Tool monitort **dass** die App läuft, nicht **wie viel** sie verdient.

## Was monitort wird

- ✅ Läuft `network3.exe` als Prozess?
- ✅ Sind Port 8080 + 8081 offen?
- ✅ Anzahl Instanzen
- 💰 N3-Token-Preis live (CoinGecko)
- 📈 Verläufe für Uptime + Preis

## Komponenten

| Service                  | Port  | Quelle                                                |
| ------------------------ | ----- | ----------------------------------------------------- |
| Network3 Node Exporter   | 9657  | dieses Repo (`exporters/network3-exporter.py`)        |
| Network3 Price Exporter  | 9658  | dieses Repo (`exporters/network3-price-exporter.py`)  |

## Installation

### Voraussetzungen
- Windows 10/11, Python 3.10+
- Network3 Edge Node App installiert + läuft
- Bestehende Prometheus + Grafana Installation

### Setup

```powershell
git clone https://github.com/<USER>/network3-monitor.git
cd network3-monitor
.\scripts\start-network3.bat
```

### Prometheus-Jobs hinzufügen

`prometheus/scrape-snippet.yml` an `scrape_configs:` in deiner bestehenden `prometheus.yml` anhängen.

```powershell
curl -X POST http://localhost:9090/-/reload
```

### Grafana-Dashboard importieren

1. Grafana → ➕ → Import → Upload JSON → `grafana/dashboard.json`
2. Prometheus-Datasource auswählen → Import
3. URL: http://localhost:3000/d/network3-monitor

## Metriken

| Metric                                | Beschreibung                                  |
| ------------------------------------- | --------------------------------------------- |
| `network3_process_running`            | 1 wenn `network3.exe` läuft, sonst 0          |
| `network3_process_count`              | Anzahl `network3.exe` Instanzen               |
| `network3_port_8080_listening`        | 1 wenn Port 8080 offen                        |
| `network3_port_8081_listening`        | 1 wenn Port 8081 offen                        |
| `n3_token_price_usd` / `_eur`         | N3-Token Spot-Preis (CoinGecko)               |
| `n3_token_price_24h_change_percent`   | 24h-Change                                    |

## Earnings? → network3.io

Die App nutzt einen WireGuard-Tunnel zum Backend. Für deine Points/Earnings/Wallet musst du auf **https://network3.io** einloggen.

Falls Network3 in einer späteren App-Version eine lokale API freigibt, lässt sich der Exporter leicht erweitern.

## Lizenz

MIT — siehe `LICENSE`.

## Credits

- [Network3](https://network3.io)
- [CoinGecko API](https://www.coingecko.com/api)
- [Prometheus](https://prometheus.io) + [Grafana](https://grafana.com)
