#!/usr/bin/env python3
"""
世界の天気予報を表示するWebアプリケーション
OpenWeatherMap APIを使用
"""

from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv
import json
from datetime import datetime, timedelta

# 環境変数を読み込み
load_dotenv()

app = Flask(__name__)

# OpenWeatherMap API設定
API_KEY = os.getenv('OPENWEATHER_API_KEY', 'your_api_key_here')
BASE_URL = "http://api.openweathermap.org/data/2.5"

# 主要都市のリスト
MAJOR_CITIES = [
    {"name": "東京", "country": "JP", "lat": 35.6762, "lon": 139.6503},
    {"name": "大阪", "country": "JP", "lat": 34.6937, "lon": 135.5023},
    {"name": "名古屋", "country": "JP", "lat": 35.1815, "lon": 136.9066},
    {"name": "札幌", "country": "JP", "lat": 43.0642, "lon": 141.3469},
    {"name": "福岡", "country": "JP", "lat": 33.5904, "lon": 130.4017},
    {"name": "ニューヨーク", "country": "US", "lat": 40.7128, "lon": -74.0060},
    {"name": "ロンドン", "country": "GB", "lat": 51.5074, "lon": -0.1278},
    {"name": "パリ", "country": "FR", "lat": 48.8566, "lon": 2.3522},
    {"name": "シドニー", "country": "AU", "lat": -33.8688, "lon": 151.2093},
    {"name": "シンガポール", "country": "SG", "lat": 1.3521, "lon": 103.8198},
    {"name": "香港", "country": "HK", "lat": 22.3193, "lon": 114.1694},
    {"name": "ソウル", "country": "KR", "lat": 37.5665, "lon": 126.9780},
    {"name": "北京", "country": "CN", "lat": 39.9042, "lon": 116.4074},
    {"name": "上海", "country": "CN", "lat": 31.2304, "lon": 121.4737},
    {"name": "バンコク", "country": "TH", "lat": 13.7563, "lon": 100.5018},
    {"name": "ドバイ", "country": "AE", "lat": 25.2048, "lon": 55.2708},
    {"name": "モスクワ", "country": "RU", "lat": 55.7558, "lon": 37.6176},
    {"name": "サンパウロ", "country": "BR", "lat": -23.5505, "lon": -46.6333},
    {"name": "メキシコシティ", "country": "MX", "lat": 19.4326, "lon": -99.1332},
    {"name": "カイロ", "country": "EG", "lat": 30.0444, "lon": 31.2357}
]


def get_weather_data(city_name, lat, lon):
    """
    指定された都市の天気データを取得
    
    Args:
        city_name (str): 都市名
        lat (float): 緯度
        lon (float): 経度
    
    Returns:
        dict: 天気データ
    """
    try:
        # 現在の天気を取得
        current_url = f"{BASE_URL}/weather"
        current_params = {
            'lat': lat,
            'lon': lon,
            'appid': API_KEY,
            'units': 'metric',
            'lang': 'ja'
        }
        
        current_response = requests.get(current_url, params=current_params, timeout=10)
        current_data = current_response.json()
        
        if current_response.status_code != 200:
            return {"error": f"API エラー: {current_data.get('message', '不明なエラー')}"}
        
        # 5日間の予報を取得
        forecast_url = f"{BASE_URL}/forecast"
        forecast_params = {
            'lat': lat,
            'lon': lon,
            'appid': API_KEY,
            'units': 'metric',
            'lang': 'ja'
        }
        
        forecast_response = requests.get(forecast_url, params=forecast_params, timeout=10)
        forecast_data = forecast_response.json()
        
        if forecast_response.status_code != 200:
            return {"error": f"予報API エラー: {forecast_data.get('message', '不明なエラー')}"}
        
        # データを整理
        weather_info = {
            "city": city_name,
            "current": {
                "temperature": round(current_data['main']['temp']),
                "feels_like": round(current_data['main']['feels_like']),
                "humidity": current_data['main']['humidity'],
                "pressure": current_data['main']['pressure'],
                "description": current_data['weather'][0]['description'],
                "icon": current_data['weather'][0]['icon'],
                "wind_speed": current_data['wind']['speed'],
                "visibility": current_data.get('visibility', 0) / 1000,  # kmに変換
                "sunrise": datetime.fromtimestamp(current_data['sys']['sunrise']).strftime('%H:%M'),
                "sunset": datetime.fromtimestamp(current_data['sys']['sunset']).strftime('%H:%M')
            },
            "forecast": []
        }
        
        # 5日間の予報を整理（3時間ごとのデータから日別にまとめる）
        daily_forecast = {}
        for item in forecast_data['list']:
            date = datetime.fromtimestamp(item['dt']).strftime('%Y-%m-%d')
            if date not in daily_forecast:
                daily_forecast[date] = {
                    "date": date,
                    "day_name": datetime.fromtimestamp(item['dt']).strftime('%A'),
                    "temps": [],
                    "descriptions": [],
                    "icons": [],
                    "humidity": [],
                    "wind_speed": []
                }
            
            daily_forecast[date]["temps"].append(item['main']['temp'])
            daily_forecast[date]["descriptions"].append(item['weather'][0]['description'])
            daily_forecast[date]["icons"].append(item['weather'][0]['icon'])
            daily_forecast[date]["humidity"].append(item['main']['humidity'])
            daily_forecast[date]["wind_speed"].append(item['wind']['speed'])
        
        # 日別データを整理
        for date, data in daily_forecast.items():
            weather_info["forecast"].append({
                "date": data["date"],
                "day_name": data["day_name"],
                "min_temp": round(min(data["temps"])),
                "max_temp": round(max(data["temps"])),
                "description": max(set(data["descriptions"]), key=data["descriptions"].count),  # 最頻値
                "icon": max(set(data["icons"]), key=data["icons"].count),  # 最頻値
                "humidity": round(sum(data["humidity"]) / len(data["humidity"])),
                "wind_speed": round(sum(data["wind_speed"]) / len(data["wind_speed"]), 1)
            })
        
        # 今日から5日間のデータのみを返す
        weather_info["forecast"] = weather_info["forecast"][:5]
        
        return weather_info
        
    except requests.exceptions.RequestException as e:
        return {"error": f"ネットワークエラー: {str(e)}"}
    except Exception as e:
        return {"error": f"予期しないエラー: {str(e)}"}


@app.route('/')
def index():
    """メインページ"""
    return render_template('index.html', cities=MAJOR_CITIES)


@app.route('/weather/<city_name>')
def get_weather(city_name):
    """指定された都市の天気を取得"""
    # 都市名から座標を取得
    city_data = None
    for city in MAJOR_CITIES:
        if city['name'] == city_name:
            city_data = city
            break
    
    if not city_data:
        return jsonify({"error": "指定された都市が見つかりません"}), 404
    
    weather_data = get_weather_data(city_data['name'], city_data['lat'], city_data['lon'])
    
    if "error" in weather_data:
        return jsonify(weather_data), 500
    
    return jsonify(weather_data)


@app.route('/weather/coordinates')
def get_weather_by_coordinates():
    """座標で天気を取得"""
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    if lat is None or lon is None:
        return jsonify({"error": "緯度と経度が必要です"}), 400
    
    weather_data = get_weather_data("指定位置", lat, lon)
    
    if "error" in weather_data:
        return jsonify(weather_data), 500
    
    return jsonify(weather_data)


@app.route('/cities')
def get_cities():
    """都市リストを取得"""
    return jsonify(MAJOR_CITIES)


if __name__ == '__main__':
    print("世界の天気予報アプリを起動します...")
    print("OpenWeatherMap APIキーが必要です。")
    print("APIキーを取得: https://openweathermap.org/api")
    print("APIキーを.envファイルに設定してください: OPENWEATHER_API_KEY=your_api_key")
    print()
    
    # ポート5000が使用されている場合は8000を使用
    import socket
    
    def is_port_in_use(port):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex(('localhost', port)) == 0
    
    port = 5000
    if is_port_in_use(port):
        port = 8000
        print(f"ポート5000が使用中のため、ポート{port}を使用します")
    
    print(f"アプリを起動中... http://localhost:{port}")
    app.run(debug=True, host='0.0.0.0', port=port)
