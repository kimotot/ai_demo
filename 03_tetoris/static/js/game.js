// テトリスゲームのJavaScript

class TetrisGame {
    constructor() {
        this.canvas = document.getElementById('gameCanvas');
        this.ctx = this.canvas.getContext('2d');
        this.nextCanvas = document.getElementById('nextCanvas');
        this.nextCtx = this.nextCanvas.getContext('2d');
        
        this.cellSize = 30;
        this.boardWidth = 10;
        this.boardHeight = 20;
        
        this.gameState = null;
        this.gameLoop = null;
        this.dropTime = 0;
        this.dropInterval = 1000; // 1秒
        this.isPaused = false;
        
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.startGame();
    }
    
    setupEventListeners() {
        // キーボードイベント
        document.addEventListener('keydown', (e) => {
            if (this.isPaused) return;
            
            switch(e.key) {
                case 'ArrowLeft':
                    e.preventDefault();
                    this.movePiece('left');
                    break;
                case 'ArrowRight':
                    e.preventDefault();
                    this.movePiece('right');
                    break;
                case 'ArrowDown':
                    e.preventDefault();
                    this.movePiece('down');
                    break;
                case 'ArrowUp':
                    e.preventDefault();
                    this.movePiece('rotate');
                    break;
                case ' ':
                    e.preventDefault();
                    this.hardDrop();
                    break;
            }
        });
        
        // ボタンイベント
        document.getElementById('restartBtn').addEventListener('click', () => {
            this.restartGame();
        });
        
        document.getElementById('pauseBtn').addEventListener('click', () => {
            this.togglePause();
        });
        
        document.getElementById('restartGameBtn').addEventListener('click', () => {
            this.restartGame();
        });
    }
    
    async startGame() {
        await this.updateGameState();
        this.gameLoop = setInterval(() => {
            if (!this.isPaused) {
                this.update();
            }
        }, 100);
    }
    
    async update() {
        this.dropTime += 100;
        if (this.dropTime >= this.dropInterval) {
            this.dropTime = 0;
            await this.movePiece('down');
        }
        
        this.draw();
    }
    
    async updateGameState() {
        try {
            const response = await fetch('/api/game/state');
            this.gameState = await response.json();
            this.updateUI();
        } catch (error) {
            console.error('ゲーム状態の取得に失敗:', error);
        }
    }
    
    async movePiece(direction) {
        try {
            const response = await fetch('/api/game/move', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ direction: direction })
            });
            
            const result = await response.json();
            if (result.success) {
                this.gameState = result.game_state;
                this.updateUI();
                
                if (this.gameState.game_over) {
                    this.gameOver();
                }
            }
        } catch (error) {
            console.error('ピースの移動に失敗:', error);
        }
    }
    
    async hardDrop() {
        // 一気に落とす
        while (true) {
            const response = await fetch('/api/game/move', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ direction: 'down' })
            });
            
            const result = await response.json();
            if (!result.success) {
                break;
            }
            this.gameState = result.game_state;
        }
        this.updateUI();
        
        if (this.gameState.game_over) {
            this.gameOver();
        }
    }
    
    async restartGame() {
        try {
            const response = await fetch('/api/game/restart', {
                method: 'POST'
            });
            
            const result = await response.json();
            if (result.success) {
                this.gameState = result.game_state;
                this.updateUI();
                this.hideGameOver();
                this.isPaused = false;
                this.dropTime = 0;
            }
        } catch (error) {
            console.error('ゲームの再開に失敗:', error);
        }
    }
    
    togglePause() {
        this.isPaused = !this.isPaused;
        const pauseBtn = document.getElementById('pauseBtn');
        pauseBtn.textContent = this.isPaused ? '再開' : '一時停止';
    }
    
    updateUI() {
        if (!this.gameState) return;
        
        document.getElementById('score').textContent = this.gameState.score;
        document.getElementById('level').textContent = this.gameState.level;
        document.getElementById('lines').textContent = this.gameState.lines_cleared;
        
        // レベルに応じて落下速度を調整
        this.dropInterval = Math.max(100, 1000 - (this.gameState.level - 1) * 100);
    }
    
    draw() {
        if (!this.gameState) return;
        
        // メインゲームボードを描画
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
        
        // ボードを描画
        for (let y = 0; y < this.boardHeight; y++) {
            for (let x = 0; x < this.boardWidth; x++) {
                const cell = this.gameState.board[y][x];
                if (cell !== 0) {
                    this.ctx.fillStyle = cell;
                    this.ctx.fillRect(
                        x * this.cellSize,
                        y * this.cellSize,
                        this.cellSize,
                        this.cellSize
                    );
                    
                    // セルの境界線
                    this.ctx.strokeStyle = '#333';
                    this.ctx.lineWidth = 1;
                    this.ctx.strokeRect(
                        x * this.cellSize,
                        y * this.cellSize,
                        this.cellSize,
                        this.cellSize
                    );
                }
            }
        }
        
        // グリッド線を描画
        this.ctx.strokeStyle = '#444';
        this.ctx.lineWidth = 1;
        
        for (let x = 0; x <= this.boardWidth; x++) {
            this.ctx.beginPath();
            this.ctx.moveTo(x * this.cellSize, 0);
            this.ctx.lineTo(x * this.cellSize, this.canvas.height);
            this.ctx.stroke();
        }
        
        for (let y = 0; y <= this.boardHeight; y++) {
            this.ctx.beginPath();
            this.ctx.moveTo(0, y * this.cellSize);
            this.ctx.lineTo(this.canvas.width, y * this.cellSize);
            this.ctx.stroke();
        }
    }
    
    gameOver() {
        clearInterval(this.gameLoop);
        document.getElementById('finalScore').textContent = this.gameState.score;
        document.getElementById('gameOver').style.display = 'flex';
    }
    
    hideGameOver() {
        document.getElementById('gameOver').style.display = 'none';
    }
}

// ゲーム開始
document.addEventListener('DOMContentLoaded', () => {
    new TetrisGame();
});

// ページの読み込み完了時の処理
window.addEventListener('load', () => {
    console.log('テトリスゲームが読み込まれました');
});

// エラーハンドリング
window.addEventListener('error', (event) => {
    console.error('ゲームエラー:', event.error);
});

// 未処理のPromise拒否をキャッチ
window.addEventListener('unhandledrejection', (event) => {
    console.error('未処理のPromise拒否:', event.reason);
});
