#!/usr/bin/env python3
"""
誕生日計算プログラムのテストスクリプト
"""

from datetime import date, timedelta
from birthday_calculator import BirthdayCalculator, parse_date

def test_birthday_calculator():
    """誕生日計算のテスト"""
    print("🧪 誕生日計算プログラムのテスト")
    print("=" * 50)
    
    calculator = BirthdayCalculator()
    
    # テストケース
    test_cases = [
        {
            'name': '30年前の誕生日',
            'birth_date': date(1994, 1, 1),
            'expected_age': 30
        },
        {
            'name': '25年前の誕生日',
            'birth_date': date(1999, 6, 15),
            'expected_age': 25
        },
        {
            'name': '10年前の誕生日',
            'birth_date': date(2014, 12, 25),
            'expected_age': 10
        },
        {
            'name': '1年前の誕生日',
            'birth_date': date(2023, 9, 13),
            'expected_age': 1
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 テストケース {i}: {test_case['name']}")
        print(f"   誕生日: {test_case['birth_date'].strftime('%Y年%m月%d日')}")
        
        try:
            info = calculator.get_birthday_info(test_case['birth_date'])
            
            print(f"   ✅ 経過日数: {info['days_since_birth']:,}日")
            print(f"   ✅ 年齢: {info['age']}歳")
            print(f"   ✅ 次の誕生日まで: {info['days_until_next_birthday']}日")
            
            # 年齢の検証
            if info['age'] == test_case['expected_age']:
                print(f"   ✅ 年齢計算: 正解")
            else:
                print(f"   ❌ 年齢計算: 期待値 {test_case['expected_age']}, 実際 {info['age']}")
            
            # 経過日数の検証
            expected_days = (calculator.today - test_case['birth_date']).days
            if info['days_since_birth'] == expected_days:
                print(f"   ✅ 経過日数計算: 正解")
            else:
                print(f"   ❌ 経過日数計算: 期待値 {expected_days}, 実際 {info['days_since_birth']}")
                
        except Exception as e:
            print(f"   ❌ エラー: {e}")

def test_date_parsing():
    """日付解析のテスト"""
    print("\n🧪 日付解析のテスト")
    print("=" * 50)
    
    test_dates = [
        '1990-01-15',
        '1990/01/15',
        '19900115',
        '2000-12-25',
        '2000/12/25',
        '20001225'
    ]
    
    for date_string in test_dates:
        try:
            parsed_date = parse_date(date_string)
            print(f"   ✅ {date_string} → {parsed_date.strftime('%Y年%m月%d日')}")
        except Exception as e:
            print(f"   ❌ {date_string} → エラー: {e}")

def test_edge_cases():
    """エッジケースのテスト"""
    print("\n🧪 エッジケースのテスト")
    print("=" * 50)
    
    calculator = BirthdayCalculator()
    
    # 今日の誕生日
    today = calculator.today
    try:
        info = calculator.get_birthday_info(today)
        print(f"   ✅ 今日の誕生日: {info['is_birthday_today']}")
        print(f"   ✅ 次の誕生日まで: {info['days_until_next_birthday']}日")
    except Exception as e:
        print(f"   ❌ 今日の誕生日テスト: {e}")
    
    # 未来の誕生日（エラーになるべき）
    future_date = today + timedelta(days=365)
    try:
        info = calculator.get_birthday_info(future_date)
        print(f"   ❌ 未来の誕生日: エラーになるべきでした")
    except ValueError as e:
        print(f"   ✅ 未来の誕生日: 正しくエラー ({e})")
    except Exception as e:
        print(f"   ❌ 未来の誕生日: 予期しないエラー ({e})")

def test_duration_formatting():
    """期間フォーマットのテスト"""
    print("\n🧪 期間フォーマットのテスト")
    print("=" * 50)
    
    calculator = BirthdayCalculator()
    
    test_durations = [
        (0, "0日"),
        (1, "1日"),
        (30, "1ヶ月"),
        (365, "1年"),
        (395, "1年1ヶ月"),
        (730, "2年"),
        (1095, "3年"),
        (1000, "2年8ヶ月25日")
    ]
    
    for days, expected in test_durations:
        result = calculator.format_duration(days)
        if result == expected:
            print(f"   ✅ {days}日 → {result}")
        else:
            print(f"   ❌ {days}日 → 期待値: {expected}, 実際: {result}")

def main():
    """メインテスト関数"""
    print("🎂 誕生日計算プログラムのテストスイート")
    print("=" * 60)
    
    # 各テストを実行
    test_birthday_calculator()
    test_date_parsing()
    test_edge_cases()
    test_duration_formatting()
    
    print("\n" + "=" * 60)
    print("🎉 テスト完了！")

if __name__ == "__main__":
    main()
