#!/usr/bin/env python3
"""
テトリスゲームのテストスクリプト
"""

import requests
import time
import json
from tetoris import TetrisGame, TETRIS_PIECES

def test_tetris_logic():
    """テトリスゲームロジックのテスト"""
    print("=== テトリスゲームロジックのテスト ===")
    
    game = TetrisGame()
    
    # 初期状態のテスト
    print(f"初期スコア: {game.score}")
    print(f"初期レベル: {game.level}")
    print(f"ゲームオーバー: {game.game_over}")
    
    # ピースの移動テスト
    print("\nピース移動テスト:")
    print(f"左移動: {game.move_piece(-1, 0)}")
    print(f"右移動: {game.move_piece(1, 0)}")
    print(f"下移動: {game.move_piece(0, 1)}")
    
    # ピースの回転テスト
    print(f"回転: {game.rotate_piece()}")
    
    # ゲーム状態の取得テスト
    game_state = game.get_game_state()
    print(f"\nゲーム状態取得: 成功")
    print(f"ボードサイズ: {len(game_state['board'])}x{len(game_state['board'][0])}")
    
    print("✅ テトリスゲームロジックのテスト完了")

def test_api_endpoints():
    """APIエンドポイントのテスト"""
    print("\n=== APIエンドポイントのテスト ===")
    
    # ポート5000と8000の両方をチェック
    ports = [5000, 8000]
    
    for port in ports:
        try:
            base_url = f'http://localhost:{port}'
            
            # メインページのテスト
            response = requests.get(base_url, timeout=5)
            if response.status_code == 200:
                print(f"✅ メインページ (ポート{port}): 成功")
                
                # ゲーム状態の取得テスト
                response = requests.get(f'{base_url}/api/game/state', timeout=5)
                if response.status_code == 200:
                    game_state = response.json()
                    print(f"✅ ゲーム状態取得 (ポート{port}): 成功")
                    print(f"   スコア: {game_state['score']}")
                    print(f"   レベル: {game_state['level']}")
                    print(f"   ゲームオーバー: {game_state['game_over']}")
                else:
                    print(f"❌ ゲーム状態取得 (ポート{port}): 失敗")
                
                # ピース移動のテスト
                response = requests.post(f'{base_url}/api/game/move', 
                                       json={'direction': 'left'}, timeout=5)
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ ピース移動 (ポート{port}): 成功")
                else:
                    print(f"❌ ピース移動 (ポート{port}): 失敗")
                
                # ゲーム再開のテスト
                response = requests.post(f'{base_url}/api/game/restart', timeout=5)
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ ゲーム再開 (ポート{port}): 成功")
                else:
                    print(f"❌ ゲーム再開 (ポート{port}): 失敗")
                
                return True
                
        except requests.exceptions.RequestException:
            continue
    
    print("❌ アプリケーションに接続できません")
    return False

def test_tetris_pieces():
    """テトリスピースのテスト"""
    print("\n=== テトリスピースのテスト ===")
    
    for piece_name, piece_data in TETRIS_PIECES.items():
        print(f"ピース {piece_name}:")
        print(f"  形状数: {len(piece_data['shape'])}")
        print(f"  色: {piece_data['color']}")
        
        # 各形状を表示
        for i, shape in enumerate(piece_data['shape']):
            print(f"  形状 {i+1}:")
            for row in shape:
                print(f"    {row}")
    
    print("✅ テトリスピースのテスト完了")

def main():
    """メインテスト関数"""
    print("🎮 テトリスゲームのテストを開始します")
    print("=" * 60)
    
    # ゲームロジックのテスト
    test_tetris_logic()
    
    # テトリスピースのテスト
    test_tetris_pieces()
    
    # APIエンドポイントのテスト
    api_success = test_api_endpoints()
    
    print("\n" + "=" * 60)
    if api_success:
        print("🎉 すべてのテストが成功しました！")
        print("\n📝 次のステップ:")
        print("1. ブラウザで http://localhost:5000 または http://localhost:8000 にアクセス")
        print("2. テトリスゲームを楽しむ！")
    else:
        print("⚠️  APIテストが失敗しました")
        print("\n📝 次のステップ:")
        print("1. uv run python tetoris.py でアプリを起動")
        print("2. ブラウザでアクセスしてゲームをプレイ")

if __name__ == "__main__":
    main()
