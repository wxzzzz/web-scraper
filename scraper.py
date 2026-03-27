#!/usr/bin/env python3
"""
WebScraper - Data collection from public APIs
"""

import json
import requests
import argparse
from datetime import datetime
from pathlib import Path


class DataScraper:
    """Scraper for various public APIs"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
    
    def scrape_weather(self, city: str) -> dict:
        """Scrape weather data using wttr.in"""
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()
        
        result = {
            "city": city,
            "timestamp": datetime.now().isoformat(),
            "temp_c": data["current_condition"][0]["temp_C"],
            "weather": data["current_condition"][0]["weatherDesc"][0]["value"],
            "humidity": data["current_condition"][0]["humidity"]
        }
        
        self._save_data("weather", result)
        return result
    
    def scrape_rates(self, base: str = "USD") -> dict:
        """Scrape exchange rates"""
        url = f"https://api.exchangerate-api.com/v4/latest/{base}"
        response = requests.get(url)
        data = response.json()
        
        result = {
            "base": base,
            "timestamp": datetime.now().isoformat(),
            "rates": {k: v for k, v in list(data["rates"].items())[:10]}
        }
        
        self._save_data("rates", result)
        return result
    
    def _save_data(self, data_type: str, data: dict):
        """Save data to JSON file"""
        filename = f"{data_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.data_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Saved to {filepath}")


def main():
    parser = argparse.ArgumentParser(description='WebScraper')
    subparsers = parser.add_subparsers(dest='command')
    
    weather_parser = subparsers.add_parser('weather')
    weather_parser.add_argument('--city', required=True)
    
    rates_parser = subparsers.add_parser('rates')
    rates_parser.add_argument('--base', default='USD')
    
    args = parser.parse_args()
    
    scraper = DataScraper()
    
    if args.command == 'weather':
        result = scraper.scrape_weather(args.city)
        print(json.dumps(result, indent=2))
    elif args.command == 'rates':
        result = scraper.scrape_rates(args.base)
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
