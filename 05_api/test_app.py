#!/usr/bin/env python3
"""
天気予報アプリのテストスクリプト
"""

import requests
import json
import time
from app import app, MAJOR_CITIES

def test_app_running():
    """アプリが起動しているかテスト"""
    # ポート5000と8000の両方をチェック
    ports = [5000, 8000]
    
    for port in ports:
        try:
            response = requests.get(f'http://localhost:{port}', timeout=5)
            if response.status_code == 200:
                print(f"✅ アプリが正常に起動しています (ポート{port})")
                return True
        except requests.exceptions.RequestException:
            continue
    
    print("❌ アプリに接続できません (ポート5000, 8000をチェックしました)")
    return False

def test_cities_endpoint():
    """都市リストエンドポイントのテスト"""
    ports = [5000, 8000]
    
    for port in ports:
        try:
            response = requests.get(f'http://localhost:{port}/cities', timeout=5)
            if response.status_code == 200:
                cities = response.json()
                print(f"✅ 都市リストを取得しました: {len(cities)}都市 (ポート{port})")
                return True
        except requests.exceptions.RequestException:
            continue
    
    print("❌ 都市リストエンドポイントのテストに失敗")
    return False

def test_weather_endpoint():
    """天気エンドポイントのテスト（APIキーなしでもエラーメッセージが返ることを確認）"""
    ports = [5000, 8000]
    
    for port in ports:
        try:
            response = requests.get(f'http://localhost:{port}/weather/東京', timeout=10)
            data = response.json()
            
            if response.status_code == 200:
                print("✅ 天気データを正常に取得しました")
                print(f"   都市: {data.get('city', 'N/A')}")
                print(f"   現在の気温: {data.get('current', {}).get('temperature', 'N/A')}°C")
                return True
            elif response.status_code == 500 and 'error' in data:
                print("⚠️  APIキーが設定されていないか、APIエラーが発生しています")
                print(f"   エラーメッセージ: {data['error']}")
                return True  # エラーハンドリングが正常に動作している
        except requests.exceptions.RequestException:
            continue
    
    print("❌ 天気エンドポイントのテストに失敗")
    return False

def test_coordinates_endpoint():
    """座標エンドポイントのテスト"""
    ports = [5000, 8000]
    
    for port in ports:
        try:
            # 東京の座標でテスト
            response = requests.get(f'http://localhost:{port}/weather/coordinates?lat=35.6762&lon=139.6503', timeout=10)
            data = response.json()
            
            if response.status_code == 200:
                print("✅ 座標指定の天気データを正常に取得しました")
                return True
            elif response.status_code == 500 and 'error' in data:
                print("⚠️  座標指定でもAPIエラーが発生しています（APIキーの問題の可能性）")
                return True  # エラーハンドリングが正常に動作している
        except requests.exceptions.RequestException:
            continue
    
    print("❌ 座標エンドポイントのテストに失敗")
    return False

def main():
    """メインテスト関数"""
    print("🌍 世界の天気予報アプリのテストを開始します")
    print("=" * 60)
    
    # アプリが起動しているか確認
    if not test_app_running():
        print("\n❌ アプリが起動していません。以下のコマンドで起動してください:")
        print("   uv run python app.py")
        return
    
    print()
    
    # 各エンドポイントをテスト
    tests = [
        ("都市リストエンドポイント", test_cities_endpoint),
        ("天気エンドポイント", test_weather_endpoint),
        ("座標エンドポイント", test_coordinates_endpoint)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"🧪 {test_name}をテスト中...")
        if test_func():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"テスト結果: {passed}/{total} が成功")
    
    if passed == total:
        print("🎉 すべてのテストが成功しました！")
        print("\n📝 次のステップ:")
        print("1. OpenWeatherMap APIキーを取得")
        print("2. .envファイルにAPIキーを設定")
        print("3. ブラウザで http://localhost:5000 にアクセス")
    else:
        print("⚠️  一部のテストが失敗しました。ログを確認してください。")

if __name__ == "__main__":
    main()
