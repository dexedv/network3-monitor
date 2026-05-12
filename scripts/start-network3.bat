@echo off
REM Start Network3 Monitoring Exporters
set EXPORTERS_DIR=%~dp0..\exporters

cd /d "%EXPORTERS_DIR%"
echo Starting Network3 Exporter (port 9657)...
start "" /B py network3-exporter.py
echo Starting Network3 Price Exporter (port 9658)...
start "" /B py network3-price-exporter.py

echo.
echo  Network3 Metrics:        http://localhost:9657/metrics
echo  Network3 Price Metrics:  http://localhost:9658/metrics
echo  Dashboard:               http://localhost:3000/d/network3-monitor
pause
