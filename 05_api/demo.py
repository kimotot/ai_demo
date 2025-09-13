#!/usr/bin/env python3
"""
天気予報アプリのデモンストレーション
"""

import webbrowser
import time
import threading
from app import app

def open_browser(port=5000):
    """ブラウザを開く"""
    time.sleep(2)  # アプリの起動を待つ
    webbrowser.open(f'http://localhost:{port}')

def main():
    print("🌍 世界の天気予報アプリのデモを開始します")
    print("=" * 60)
    print("📋 機能:")
    print("   • 世界中の20都市の天気予報")
    print("   • 現在位置の天気予報")
    print("   • 現在の天気情報（気温、湿度、気圧、風速など）")
    print("   • 5日間の天気予報")
    print("   • レスポンシブデザイン")
    print()
    print("⚠️  注意: OpenWeatherMap APIキーが必要です")
    print("   APIキーを取得: https://openweathermap.org/api")
    print("   .envファイルに設定してください")
    print()
    # ポート5000が使用されている場合は8000を使用
    import socket
    
    def is_port_in_use(port):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex(('localhost', port)) == 0
    
    port = 5000
    if is_port_in_use(port):
        port = 8000
        print(f"⚠️  ポート5000が使用中のため、ポート{port}を使用します")
    
    print("🚀 アプリを起動中...")
    print("   ブラウザが自動で開きます")
    print(f"   手動でアクセスする場合: http://localhost:{port}")
    print()
    print("⏹️  停止するには Ctrl+C を押してください")
    print("=" * 60)
    
    # ブラウザを別スレッドで開く
    browser_thread = threading.Thread(target=open_browser, args=(port,))
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Flaskアプリを起動
        app.run(debug=False, host='0.0.0.0', port=port)
    except KeyboardInterrupt:
        print("\n👋 アプリを終了します")

if __name__ == "__main__":
    main()
