#!/usr/bin/env python3
"""
誕生日から今日までの経過日数を素早く計算するスクリプト
コマンドライン引数で直接計算可能
"""

import sys
from datetime import date
from birthday_calculator import BirthdayCalculator, parse_date

def quick_calculate(birth_date_string):
    """
    誕生日から今日までの経過日数を素早く計算
    
    Args:
        birth_date_string (str): 誕生日文字列
        
    Returns:
        dict: 計算結果
    """
    try:
        birth_date = parse_date(birth_date_string)
        calculator = BirthdayCalculator()
        info = calculator.get_birthday_info(birth_date)
        
        return {
            'success': True,
            'data': info,
            'calculator': calculator
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

def main():
    """メイン関数"""
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  python quick_calc.py <誕生日>")
        print("  python quick_calc.py 1990-01-15")
        print("  python quick_calc.py 1990/01/15")
        print("  python quick_calc.py 19900115")
        sys.exit(1)
    
    birth_date_string = sys.argv[1]
    result = quick_calculate(birth_date_string)
    
    if not result['success']:
        print(f"❌ エラー: {result['error']}")
        sys.exit(1)
    
    info = result['data']
    calculator = result['calculator']
    
    # 結果を表示
    print(f"🎂 誕生日: {info['birth_date'].strftime('%Y年%m月%d日')}")
    print(f"📅 今日: {calculator.today.strftime('%Y年%m月%d日')}")
    print(f"⏰ 経過日数: {info['days_since_birth']:,}日")
    print(f"📈 経過期間: {calculator.format_duration(info['days_since_birth'])}")
    print(f"🎈 現在の年齢: {info['age']}歳")
    
    if info['is_birthday_today']:
        print("🎉 お誕生日おめでとうございます！")
    else:
        print(f"🎁 次の誕生日まで: {info['days_until_next_birthday']}日")

if __name__ == "__main__":
    main()
