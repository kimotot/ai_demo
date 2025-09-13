# 世界の天気予報Webアプリケーション

OpenWeatherMap APIを使用して世界中の都市の天気予報を表示するWebアプリケーションです。

## 機能

- 🌍 世界中の主要都市の天気予報
- 📍 現在位置の天気予報
- 🌡️ 現在の天気情報（気温、湿度、気圧、風速など）
- 📅 5日間の天気予報
- 📱 レスポンシブデザイン
- 🎨 美しいUI/UX

## 対応都市

- 日本: 東京、大阪、名古屋、札幌、福岡
- アジア: シンガポール、香港、ソウル、北京、上海、バンコク
- ヨーロッパ: ロンドン、パリ、モスクワ
- アメリカ: ニューヨーク、サンパウロ、メキシコシティ
- その他: シドニー、ドバイ、カイロ

## セットアップ

### 1. 依存関係のインストール

```bash
# uvを使用する場合
uv add flask requests python-dotenv

# pipを使用する場合
pip install flask requests python-dotenv
```

### 2. OpenWeatherMap APIキーの取得

1. [OpenWeatherMap](https://openweathermap.org/api)にアクセス
2. アカウントを作成
3. APIキーを取得

### 3. 環境変数の設定

`env_example.txt`を参考に`.env`ファイルを作成：

```bash
cp env_example.txt .env
```

`.env`ファイルを編集してAPIキーを設定：

```
OPENWEATHER_API_KEY=your_actual_api_key_here
```

### 4. アプリケーションの起動

```bash
# uvを使用する場合
uv run python app.py

# 通常のPythonを使用する場合
python app.py
```

アプリケーションは `http://localhost:5000` で起動します。

## 使用方法

1. ブラウザで `http://localhost:5000` にアクセス
2. 都市選択ボタンから都市を選択
3. または「現在位置の天気を取得」ボタンで現在地の天気を確認
4. 現在の天気と5日間の予報が表示されます

## 技術スタック

- **バックエンド**: Python Flask
- **フロントエンド**: HTML5, CSS3, JavaScript (ES6+)
- **UIフレームワーク**: Bootstrap 5
- **アイコン**: Font Awesome
- **API**: OpenWeatherMap API
- **環境管理**: python-dotenv

## ファイル構成

```
05_api/
├── app.py                 # Flaskアプリケーション
├── templates/
│   └── index.html        # メインHTMLテンプレート
├── static/
│   ├── css/
│   │   └── style.css     # カスタムCSS
│   └── js/
│       └── app.js        # JavaScript
├── env_example.txt       # 環境変数の例
└── README.md            # このファイル
```

## API エンドポイント

- `GET /` - メインページ
- `GET /weather/<city_name>` - 指定都市の天気
- `GET /weather/coordinates?lat=<lat>&lon=<lon>` - 座標指定の天気
- `GET /cities` - 対応都市リスト

## 注意事項

- OpenWeatherMap APIキーが必要です
- APIの利用制限にご注意ください
- 位置情報の取得にはブラウザの許可が必要です

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
