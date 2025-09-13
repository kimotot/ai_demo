#!/usr/bin/env python3
"""
テトリスゲーム - Flask版
要求仕様書に従って実装
"""

from flask import Flask, render_template, jsonify, request
import json
import random
import socket

app = Flask(__name__)

# テトリスのゲームボードサイズ
BOARD_WIDTH = 10
BOARD_HEIGHT = 20

# テトリスピースの定義
TETRIS_PIECES = {
    'I': {
        'shape': [
            ['.....',
             '..#..',
             '..#..',
             '..#..',
             '..#..'],
            ['.....',
             '.....',
             '####.',
             '.....',
             '.....']
        ],
        'color': '#00FFFF'
    },
    'O': {
        'shape': [
            ['.....',
             '.....',
             '.##..',
             '.##..',
             '.....']
        ],
        'color': '#FFFF00'
    },
    'T': {
        'shape': [
            ['.....',
             '.....',
             '.#...',
             '###..',
             '.....'],
            ['.....',
             '.....',
             '.#...',
             '.##..',
             '.#...'],
            ['.....',
             '.....',
             '.....',
             '###..',
             '.#...'],
            ['.....',
             '.....',
             '.#...',
             '##...',
             '.#...']
        ],
        'color': '#800080'
    },
    'S': {
        'shape': [
            ['.....',
             '.....',
             '.##..',
             '##...',
             '.....'],
            ['.....',
             '.#...',
             '.##..',
             '..#..',
             '.....']
        ],
        'color': '#00FF00'
    },
    'Z': {
        'shape': [
            ['.....',
             '.....',
             '##...',
             '.##..',
             '.....'],
            ['.....',
             '..#..',
             '.##..',
             '.#...',
             '.....']
        ],
        'color': '#FF0000'
    },
    'J': {
        'shape': [
            ['.....',
             '.#...',
             '.#...',
             '##...',
             '.....'],
            ['.....',
             '.....',
             '#....',
             '###..',
             '.....'],
            ['.....',
             '.##..',
             '.#...',
             '.#...',
             '.....'],
            ['.....',
             '.....',
             '###..',
             '..#..',
             '.....']
        ],
        'color': '#0000FF'
    },
    'L': {
        'shape': [
            ['.....',
             '..#..',
             '..#..',
             '.##..',
             '.....'],
            ['.....',
             '.....',
             '###..',
             '#....',
             '.....'],
            ['.....',
             '##...',
             '.#...',
             '.#...',
             '.....'],
            ['.....',
             '.....',
             '..#..',
             '###..',
             '.....']
        ],
        'color': '#FFA500'
    }
}

class TetrisGame:
    def __init__(self):
        self.board = [[0 for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]
        self.current_piece = None
        self.current_x = 0
        self.current_y = 0
        self.current_rotation = 0
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.spawn_new_piece()
    
    def spawn_new_piece(self):
        """新しいピースを生成"""
        piece_type = random.choice(list(TETRIS_PIECES.keys()))
        self.current_piece = TETRIS_PIECES[piece_type]
        self.current_x = BOARD_WIDTH // 2 - 2
        self.current_y = 0
        self.current_rotation = 0
        
        # ゲームオーバーチェック
        if self.check_collision():
            self.game_over = True
    
    def get_current_shape(self):
        """現在のピースの形状を取得"""
        return self.current_piece['shape'][self.current_rotation]
    
    def check_collision(self, dx=0, dy=0, rotation=None):
        """衝突チェック"""
        if rotation is None:
            rotation = self.current_rotation
        
        shape = self.current_piece['shape'][rotation]
        
        for y, row in enumerate(shape):
            for x, cell in enumerate(row):
                if cell == '#':
                    new_x = self.current_x + x + dx
                    new_y = self.current_y + y + dy
                    
                    # 境界チェック
                    if (new_x < 0 or new_x >= BOARD_WIDTH or 
                        new_y >= BOARD_HEIGHT or 
                        (new_y >= 0 and self.board[new_y][new_x] != 0)):
                        return True
        return False
    
    def move_piece(self, dx, dy):
        """ピースを移動"""
        if not self.check_collision(dx, dy):
            self.current_x += dx
            self.current_y += dy
            return True
        return False
    
    def rotate_piece(self):
        """ピースを回転"""
        new_rotation = (self.current_rotation + 1) % len(self.current_piece['shape'])
        if not self.check_collision(rotation=new_rotation):
            self.current_rotation = new_rotation
            return True
        return False
    
    def drop_piece(self):
        """ピースを下に落とす"""
        if self.move_piece(0, 1):
            return True
        else:
            self.place_piece()
            self.clear_lines()
            self.spawn_new_piece()
            return False
    
    def place_piece(self):
        """ピースをボードに配置"""
        shape = self.get_current_shape()
        for y, row in enumerate(shape):
            for x, cell in enumerate(row):
                if cell == '#':
                    board_y = self.current_y + y
                    board_x = self.current_x + x
                    if 0 <= board_y < BOARD_HEIGHT and 0 <= board_x < BOARD_WIDTH:
                        self.board[board_y][board_x] = self.current_piece['color']
    
    def clear_lines(self):
        """ラインをクリア"""
        lines_to_clear = []
        for y in range(BOARD_HEIGHT):
            if all(cell != 0 for cell in self.board[y]):
                lines_to_clear.append(y)
        
        # ラインをクリア
        for y in lines_to_clear:
            del self.board[y]
            self.board.insert(0, [0 for _ in range(BOARD_WIDTH)])
        
        # スコア計算
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += len(lines_to_clear) * 100 * self.level
            self.level = self.lines_cleared // 10 + 1
    
    def get_board_with_piece(self):
        """現在のピースを含むボードを取得"""
        board = [row[:] for row in self.board]
        if self.current_piece and not self.game_over:
            shape = self.get_current_shape()
            for y, row in enumerate(shape):
                for x, cell in enumerate(row):
                    if cell == '#':
                        board_y = self.current_y + y
                        board_x = self.current_x + x
                        if 0 <= board_y < BOARD_HEIGHT and 0 <= board_x < BOARD_WIDTH:
                            board[board_y][board_x] = self.current_piece['color']
        return board
    
    def get_game_state(self):
        """ゲーム状態を取得"""
        return {
            'board': self.get_board_with_piece(),
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'game_over': self.game_over
        }

# グローバルゲームインスタンス
game = TetrisGame()

@app.route('/')
def index():
    """メインページ"""
    return render_template('index.html')

@app.route('/api/game/state')
def get_game_state():
    """ゲーム状態を取得"""
    return jsonify(game.get_game_state())

@app.route('/api/game/move', methods=['POST'])
def move_piece():
    """ピースを移動"""
    data = request.get_json()
    direction = data.get('direction')
    
    if game.game_over:
        return jsonify({'success': False, 'message': 'Game Over'})
    
    success = False
    if direction == 'left':
        success = game.move_piece(-1, 0)
    elif direction == 'right':
        success = game.move_piece(1, 0)
    elif direction == 'down':
        success = game.drop_piece()
    elif direction == 'rotate':
        success = game.rotate_piece()
    
    return jsonify({
        'success': success,
        'game_state': game.get_game_state()
    })

@app.route('/api/game/restart', methods=['POST'])
def restart_game():
    """ゲームを再開"""
    global game
    game = TetrisGame()
    return jsonify({'success': True, 'game_state': game.get_game_state()})

def find_available_port():
    """利用可能なポートを検索"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        s.listen(1)
        port = s.getsockname()[1]
    return port

if __name__ == '__main__':
    # ポート5000が使用されている場合は別のポートを使用
    port = 5000
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('localhost', port))
    except OSError:
        port = find_available_port()
        print(f"ポート5000が使用中のため、ポート{port}を使用します")
    
    print(f"テトリスゲームを起動します...")
    print(f"ブラウザで http://localhost:{port} にアクセスしてください")
    
    app.run(debug=True, host='0.0.0.0', port=port)
