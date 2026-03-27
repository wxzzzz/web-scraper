#!/usr/bin/env python3
"""
Simple dashboard to visualize scraped data
"""

import json
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler


class DashboardHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(self.get_dashboard_html().encode())
        elif self.path == '/api/data':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(self.get_latest_data()).encode())
        else:
            super().do_GET()
    
    def get_latest_data(self):
        data_dir = Path('data')
        if not data_dir.exists():
            return {}
        
        latest = {}
        for data_type in ['weather', 'rates']:
            files = sorted(data_dir.glob(f'{data_type}_*.json'))
            if files:
                with open(files[-1]) as f:
                    latest[data_type] = json.load(f)
        return latest
    
    def get_dashboard_html(self):
        return """
<!DOCTYPE html>
<html>
<head>
    <title>Data Dashboard</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f5f5f5; }
        .card { background: white; padding: 20px; margin: 20px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { color: #333; }
        .data { font-size: 24px; color: #0066cc; }
    </style>
</head>
<body>
    <h1>📊 Data Dashboard</h1>
    <div id="content">Loading...</div>
    <script>
        fetch('/api/data')
            .then(r => r.json())
            .then(data => {
                let html = '';
                if (data.weather) {
                    html += `<div class="card">
                        <h2>🌤️ Weather: ${data.weather.city}</h2>
                        <div class="data">${data.weather.temp_c}°C - ${data.weather.weather}</div>
                        <p>Humidity: ${data.weather.humidity}%</p>
                    </div>`;
                }
                if (data.rates) {
                    html += `<div class="card"><h2>💱 Exchange Rates (${data.rates.base})</h2>`;
                    for (let [curr, rate] of Object.entries(data.rates.rates)) {
                        html += `<p>${curr}: ${rate.toFixed(2)}</p>`;
                    }
                    html += '</div>';
                }
                document.getElementById('content').innerHTML = html || 'No data yet';
            });
    </script>
</body>
</html>
"""


def main():
    port = 8000
    server = HTTPServer(('localhost', port), DashboardHandler)
    print(f"Dashboard running at http://localhost:{port}")
    server.serve_forever()


if __name__ == '__main__':
    main()
