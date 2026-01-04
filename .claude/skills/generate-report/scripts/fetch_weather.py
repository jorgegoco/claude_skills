#!/usr/bin/env python3
"""
Spain Weekly Weather Report - Weather Data Fetcher
Fetches current and forecast weather data from Open-Meteo API (free, no API key required)
"""

import sys
import json
import requests
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional
import time


class WeatherFetcher:
    """Fetches weather data from Open-Meteo API (completely free, no registration)"""

    BASE_URL = "https://api.open-meteo.com/v1/forecast"
    CACHE_DURATION_MINUTES = 30

    # Major Spanish cities with coordinates
    SPANISH_CITIES = [
        {"name": "Madrid", "lat": 40.4168, "lon": -3.7038, "region": "Central"},
        {"name": "Barcelona", "lat": 41.3851, "lon": 2.1734, "region": "Mediterranean"},
        {"name": "Valencia", "lat": 39.4699, "lon": -0.3763, "region": "Mediterranean"},
        {"name": "Seville", "lat": 37.3891, "lon": -5.9845, "region": "Southern"},
        {"name": "Bilbao", "lat": 43.2630, "lon": -2.9350, "region": "Northern"},
        {"name": "Málaga", "lat": 36.7213, "lon": -4.4214, "region": "Southern"},
        {"name": "Zaragoza", "lat": 41.6488, "lon": -0.8891, "region": "Northeast"},
        {"name": "Alicante", "lat": 38.3452, "lon": -0.4810, "region": "Mediterranean"},
    ]

    # WMO Weather interpretation codes
    # Source: https://open-meteo.com/en/docs
    WEATHER_CODES = {
        0: {"description": "Clear sky", "condition": "Clear"},
        1: {"description": "Mainly clear", "condition": "Mostly Clear"},
        2: {"description": "Partly cloudy", "condition": "Partly Cloudy"},
        3: {"description": "Overcast", "condition": "Cloudy"},
        45: {"description": "Fog", "condition": "Fog"},
        48: {"description": "Depositing rime fog", "condition": "Fog"},
        51: {"description": "Light drizzle", "condition": "Drizzle"},
        53: {"description": "Moderate drizzle", "condition": "Drizzle"},
        55: {"description": "Dense drizzle", "condition": "Drizzle"},
        56: {"description": "Light freezing drizzle", "condition": "Freezing Drizzle"},
        57: {"description": "Dense freezing drizzle", "condition": "Freezing Drizzle"},
        61: {"description": "Slight rain", "condition": "Rain"},
        63: {"description": "Moderate rain", "condition": "Rain"},
        65: {"description": "Heavy rain", "condition": "Rain"},
        66: {"description": "Light freezing rain", "condition": "Freezing Rain"},
        67: {"description": "Heavy freezing rain", "condition": "Freezing Rain"},
        71: {"description": "Slight snow", "condition": "Snow"},
        73: {"description": "Moderate snow", "condition": "Snow"},
        75: {"description": "Heavy snow", "condition": "Snow"},
        77: {"description": "Snow grains", "condition": "Snow"},
        80: {"description": "Slight rain showers", "condition": "Rain Showers"},
        81: {"description": "Moderate rain showers", "condition": "Rain Showers"},
        82: {"description": "Violent rain showers", "condition": "Rain Showers"},
        85: {"description": "Slight snow showers", "condition": "Snow Showers"},
        86: {"description": "Heavy snow showers", "condition": "Snow Showers"},
        95: {"description": "Thunderstorm", "condition": "Thunderstorm"},
        96: {"description": "Thunderstorm with slight hail", "condition": "Thunderstorm"},
        99: {"description": "Thunderstorm with heavy hail", "condition": "Thunderstorm"},
    }

    def __init__(self):
        """Initialize weather fetcher"""
        self.cache_dir = Path(__file__).parent.parent / "cache"
        self.cache_dir.mkdir(exist_ok=True)

    def _get_cache_path(self, cache_key: str) -> Path:
        """Get cache file path for a given key"""
        return self.cache_dir / f"{cache_key}.json"

    def _is_cache_valid(self, cache_path: Path) -> bool:
        """Check if cache file exists and is recent enough"""
        if not cache_path.exists():
            return False

        cache_age = datetime.now() - datetime.fromtimestamp(cache_path.stat().st_mtime)
        return cache_age < timedelta(minutes=self.CACHE_DURATION_MINUTES)

    def _load_cache(self, cache_key: str) -> Optional[Dict]:
        """Load data from cache if valid"""
        cache_path = self._get_cache_path(cache_key)
        if self._is_cache_valid(cache_path):
            try:
                with open(cache_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Failed to load cache: {e}")
        return None

    def _save_cache(self, cache_key: str, data: Dict):
        """Save data to cache"""
        cache_path = self._get_cache_path(cache_key)
        try:
            with open(cache_path, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Warning: Failed to save cache: {e}")

    def _get_weather_description(self, code: int) -> Dict[str, str]:
        """Convert WMO weather code to description"""
        return self.WEATHER_CODES.get(code, {"description": "Unknown", "condition": "Unknown"})

    def _make_request(self, lat: float, lon: float) -> Optional[Dict]:
        """Make API request with error handling and retry logic"""
        params = {
            'latitude': lat,
            'longitude': lon,
            'current': 'temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,cloud_cover,pressure_msl,wind_speed_10m,wind_direction_10m',
            'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,weather_code,wind_speed_10m_max,wind_direction_10m_dominant',
            'timezone': 'Europe/Madrid',
            'forecast_days': 7
        }

        for attempt in range(3):
            try:
                response = requests.get(self.BASE_URL, params=params, timeout=10)
                response.raise_for_status()
                return response.json()
            except requests.exceptions.RequestException as e:
                if attempt == 2:  # Last attempt
                    print(f"Error fetching data: {e}")
                    return None
                time.sleep(1)  # Wait before retry

        return None

    def get_weather(self, lat: float, lon: float, city_name: str) -> Optional[Dict]:
        """Fetch current and forecast weather for a location"""
        cache_key = f"weather_{city_name.lower()}"

        # Check cache first
        cached = self._load_cache(cache_key)
        if cached:
            print(f"Using cached weather data for {city_name}")
            return cached

        # Fetch from API
        print(f"Fetching weather data for {city_name}...")
        data = self._make_request(lat, lon)

        if data:
            self._save_cache(cache_key, data)

        return data

    def process_weather_data(self, raw_data: Dict, city: Dict) -> Dict:
        """Process raw API data into our format"""
        if not raw_data:
            return None

        current = raw_data.get('current', {})
        daily = raw_data.get('daily', {})

        # Get current weather description
        current_code = current.get('weather_code', 0)
        current_weather = self._get_weather_description(current_code)

        # Process daily forecasts
        forecast = []
        for i in range(len(daily.get('time', []))):
            day_code = daily['weather_code'][i]
            day_weather = self._get_weather_description(day_code)

            day_data = {
                'date': daily['time'][i],
                'temp_max': round(daily['temperature_2m_max'][i], 1),
                'temp_min': round(daily['temperature_2m_min'][i], 1),
                'temp_avg': round((daily['temperature_2m_max'][i] + daily['temperature_2m_min'][i]) / 2, 1),
                'condition': day_weather['condition'],
                'description': day_weather['description'],
                'icon': str(day_code),
                'precipitation_mm': round(daily['precipitation_sum'][i], 1),
                'precipitation_probability': daily.get('precipitation_probability_max', [0] * 7)[i],
                'wind_speed_avg': round(daily['wind_speed_10m_max'][i], 1),
                'wind_direction': daily.get('wind_direction_10m_dominant', [0] * 7)[i],
                'humidity_avg': 0,  # Not available in daily, use current as placeholder
                'pressure_avg': round(current.get('pressure_msl', 1013), 0),
            }
            forecast.append(day_data)

        processed = {
            'name': city['name'],
            'region': city.get('region', 'Unknown'),
            'coordinates': {
                'lat': city['lat'],
                'lon': city['lon']
            },
            'current': {
                'temp': round(current.get('temperature_2m', 0), 1),
                'feels_like': round(current.get('apparent_temperature', 0), 1),
                'temp_min': round(daily['temperature_2m_min'][0], 1) if daily.get('temperature_2m_min') else 0,
                'temp_max': round(daily['temperature_2m_max'][0], 1) if daily.get('temperature_2m_max') else 0,
                'pressure': round(current.get('pressure_msl', 1013), 0),
                'humidity': current.get('relative_humidity_2m', 0),
                'condition': current_weather['condition'],
                'description': current_weather['description'],
                'icon': str(current_code),
                'wind_speed': round(current.get('wind_speed_10m', 0), 1),
                'wind_deg': current.get('wind_direction_10m', 0),
                'clouds': current.get('cloud_cover', 0),
                'dt': int(datetime.now().timestamp()),
                'sunrise': 0,  # Not provided by Open-Meteo in this endpoint
                'sunset': 0,
            },
            'forecast': forecast
        }

        return processed

    def fetch_all_cities(self, cities: Optional[List[Dict]] = None) -> Dict:
        """Fetch weather data for all specified cities"""
        if cities is None:
            cities = self.SPANISH_CITIES

        report_data = {
            'generated_at': datetime.now().isoformat(),
            'data_source': 'Open-Meteo API (https://open-meteo.com)',
            'cities': []
        }

        for city in cities:
            print(f"\n{'='*50}")
            print(f"Processing {city['name']}...")
            print(f"{'='*50}")

            # Fetch weather data
            raw_data = self.get_weather(city['lat'], city['lon'], city['name'])

            if raw_data:
                processed = self.process_weather_data(raw_data, city)
                if processed:
                    report_data['cities'].append(processed)
                    print(f"✓ Successfully fetched data for {city['name']}")
            else:
                print(f"✗ Failed to fetch data for {city['name']}")

        return report_data


def main():
    """Main entry point for weather data fetching"""
    import argparse

    parser = argparse.ArgumentParser(description='Fetch weather data for Spanish cities using Open-Meteo API')
    parser.add_argument('--output', default='weather_data.json', help='Output JSON file')
    parser.add_argument('--cities', help='Comma-separated list of cities (default: all major cities)')

    args = parser.parse_args()

    try:
        fetcher = WeatherFetcher()

        # Filter cities if specified
        cities = None
        if args.cities:
            city_names = [c.strip() for c in args.cities.split(',')]
            cities = [c for c in WeatherFetcher.SPANISH_CITIES if c['name'] in city_names]
            if not cities:
                print(f"Error: No matching cities found for: {args.cities}")
                sys.exit(1)

        # Fetch data
        print("\nSpain Weekly Weather Report - Data Fetcher")
        print("Using Open-Meteo API (100% Free, No API Key Required)")
        print(f"{'='*50}\n")

        data = fetcher.fetch_all_cities(cities)

        # Save to file
        output_path = Path(args.output)
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"\n{'='*50}")
        print(f"✓ Weather data saved to: {output_path.absolute()}")
        print(f"Cities processed: {len(data['cities'])}")
        print(f"Data source: Open-Meteo API")
        print(f"{'='*50}\n")

        return 0

    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
