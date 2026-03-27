# WebScraper Dashboard

A lightweight web scraper with data visualization dashboard.

## Features

- 🌐 Scrape public APIs (weather, exchange rates, news)
- 💾 Store data in JSON/CSV format
- 📊 Simple HTML dashboard for visualization
- ⏰ Scheduled scraping support

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Scrape weather data
python scraper.py weather --city Beijing

# Scrape exchange rates
python scraper.py rates --base USD

# Start dashboard
python dashboard.py
```

Then open http://localhost:8000 in your browser.

## Requirements

- Python 3.8+
- See requirements.txt

## License

MIT
