// 天気予報アプリのJavaScript

class WeatherApp {
    constructor() {
        this.currentCity = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.loadDefaultCity();
    }

    bindEvents() {
        // 都市選択ボタンのイベント
        document.querySelectorAll('.city-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const cityName = e.target.dataset.city;
                this.selectCity(cityName);
            });
        });

        // 現在位置ボタンのイベント
        document.getElementById('current-location-btn').addEventListener('click', () => {
            this.getCurrentLocationWeather();
        });
    }

    selectCity(cityName) {
        // アクティブなボタンの更新
        document.querySelectorAll('.city-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-city="${cityName}"]`).classList.add('active');

        this.currentCity = cityName;
        this.loadWeatherData(cityName);
    }

    async loadWeatherData(cityName) {
        this.showLoading();
        this.hideError();

        try {
            const response = await fetch(`/weather/${encodeURIComponent(cityName)}`);
            const data = await response.json();

            if (response.ok) {
                this.displayWeatherData(data);
            } else {
                this.showError(data.error || '天気データの取得に失敗しました');
            }
        } catch (error) {
            this.showError('ネットワークエラーが発生しました');
            console.error('Error:', error);
        } finally {
            this.hideLoading();
        }
    }

    async getCurrentLocationWeather() {
        if (!navigator.geolocation) {
            this.showError('このブラウザは位置情報をサポートしていません');
            return;
        }

        this.showLoading();
        this.hideError();

        navigator.geolocation.getCurrentPosition(
            async (position) => {
                try {
                    const { latitude, longitude } = position.coords;
                    const response = await fetch(`/weather/coordinates?lat=${latitude}&lon=${longitude}`);
                    const data = await response.json();

                    if (response.ok) {
                        this.displayWeatherData(data);
                    } else {
                        this.showError(data.error || '現在位置の天気データの取得に失敗しました');
                    }
                } catch (error) {
                    this.showError('ネットワークエラーが発生しました');
                    console.error('Error:', error);
                } finally {
                    this.hideLoading();
                }
            },
            (error) => {
                this.hideLoading();
                let errorMessage = '位置情報の取得に失敗しました';
                
                switch (error.code) {
                    case error.PERMISSION_DENIED:
                        errorMessage = '位置情報の使用が拒否されました';
                        break;
                    case error.POSITION_UNAVAILABLE:
                        errorMessage = '位置情報が利用できません';
                        break;
                    case error.TIMEOUT:
                        errorMessage = '位置情報の取得がタイムアウトしました';
                        break;
                }
                
                this.showError(errorMessage);
            }
        );
    }

    displayWeatherData(data) {
        // 現在の天気を表示
        this.displayCurrentWeather(data.current, data.city);
        
        // 5日間の予報を表示
        this.displayForecast(data.forecast);
        
        // 天気コンテナを表示
        document.getElementById('weather-container').style.display = 'block';
        
        // ページトップにスクロール
        document.getElementById('weather-container').scrollIntoView({ 
            behavior: 'smooth' 
        });
    }

    displayCurrentWeather(current, cityName) {
        document.getElementById('current-city').textContent = cityName;
        document.getElementById('current-temp').textContent = current.temperature;
        document.getElementById('current-desc').textContent = current.description;
        document.getElementById('current-feels-like').textContent = current.feels_like;
        document.getElementById('current-humidity').textContent = current.humidity;
        document.getElementById('current-pressure').textContent = current.pressure;
        document.getElementById('current-wind').textContent = current.wind_speed;
        document.getElementById('current-visibility').textContent = current.visibility;
        document.getElementById('current-sunrise').textContent = current.sunrise;
        document.getElementById('current-sunset').textContent = current.sunset;

        // 天気アイコンを設定
        const iconUrl = `https://openweathermap.org/img/wn/${current.icon}@2x.png`;
        document.getElementById('current-icon').src = iconUrl;
        document.getElementById('current-icon').alt = current.description;
    }

    displayForecast(forecast) {
        const container = document.getElementById('forecast-container');
        container.innerHTML = '';

        forecast.forEach(day => {
            const dayCard = this.createForecastCard(day);
            container.appendChild(dayCard);
        });
    }

    createForecastCard(day) {
        const col = document.createElement('div');
        col.className = 'col-md-2 col-sm-4 col-6 mb-3';

        const card = document.createElement('div');
        card.className = 'card forecast-card';

        const dayNames = {
            'Monday': '月曜日',
            'Tuesday': '火曜日',
            'Wednesday': '水曜日',
            'Thursday': '木曜日',
            'Friday': '金曜日',
            'Saturday': '土曜日',
            'Sunday': '日曜日'
        };

        const dayName = dayNames[day.day_name] || day.day_name;
        const date = new Date(day.date).toLocaleDateString('ja-JP', { 
            month: 'short', 
            day: 'numeric' 
        });

        const iconUrl = `https://openweathermap.org/img/wn/${day.icon}@2x.png`;

        card.innerHTML = `
            <div class="card-body">
                <div class="forecast-day">${dayName}</div>
                <div class="forecast-date">${date}</div>
                <img src="${iconUrl}" alt="${day.description}" class="forecast-icon">
                <div class="forecast-temp">
                    ${day.max_temp}° / ${day.min_temp}°
                </div>
                <div class="forecast-desc">${day.description}</div>
                <div class="forecast-details">
                    <div><i class="fas fa-tint"></i> ${day.humidity}%</div>
                    <div><i class="fas fa-wind"></i> ${day.wind_speed}m/s</div>
                </div>
            </div>
        `;

        col.appendChild(card);
        return col;
    }

    loadDefaultCity() {
        // デフォルトで東京の天気を表示
        this.selectCity('東京');
    }

    showLoading() {
        document.getElementById('loading').style.display = 'block';
        document.getElementById('weather-container').style.display = 'none';
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
    }

    showError(message) {
        const errorElement = document.getElementById('error-message');
        const errorText = document.getElementById('error-text');
        errorText.textContent = message;
        errorElement.style.display = 'block';
        document.getElementById('weather-container').style.display = 'none';
    }

    hideError() {
        document.getElementById('error-message').style.display = 'none';
    }
}

// アプリケーションの初期化
document.addEventListener('DOMContentLoaded', () => {
    new WeatherApp();
});

// エラーハンドリング
window.addEventListener('error', (event) => {
    console.error('Global error:', event.error);
});

// 未処理のPromise拒否をキャッチ
window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event.reason);
});
