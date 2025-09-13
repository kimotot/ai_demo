#!/usr/bin/env python3
"""
簡単なテストスクリプト
"""

from app import app, MAJOR_CITIES
import os

def test_app_import():
    """アプリのインポートテスト"""
    print("✅ アプリのインポートが成功しました")
    print(f"   対応都市数: {len(MAJOR_CITIES)}")
    print(f"   最初の都市: {MAJOR_CITIES[0]['name']}")

def test_environment():
    """環境変数のテスト"""
    api_key = os.getenv('OPENWEATHER_API_KEY')
    if api_key and api_key != 'your_api_key_here':
        print("✅ APIキーが設定されています")
    else:
        print("⚠️  APIキーが設定されていません")
        print("   .envファイルにOPENWEATHER_API_KEYを設定してください")

def test_cities_data():
    """都市データのテスト"""
    print("\n📋 対応都市リスト:")
    for i, city in enumerate(MAJOR_CITIES[:5], 1):
        print(f"   {i}. {city['name']} ({city['country']})")
    print(f"   ... 他 {len(MAJOR_CITIES) - 5} 都市")

def main():
    print("🧪 天気予報アプリの基本テスト")
    print("=" * 40)
    
    test_app_import()
    test_environment()
    test_cities_data()
    
    print("\n" + "=" * 40)
    print("✅ 基本テストが完了しました")
    print("\n📝 次のステップ:")
    print("1. .envファイルを作成してAPIキーを設定")
    print("2. uv run python app.py でアプリを起動")
    print("3. ブラウザで http://localhost:5000 にアクセス")

if __name__ == "__main__":
    main()
