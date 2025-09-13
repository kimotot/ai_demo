#!/usr/bin/env python3
"""
誕生日から今日までの経過日数を計算するプログラム
"""

from datetime import datetime, date, timedelta
import sys

class BirthdayCalculator:
    def __init__(self):
        self.today = date.today()
    
    def calculate_days_since_birth(self, birth_date):
        """
        誕生日から今日までの経過日数を計算
        
        Args:
            birth_date (date): 誕生日
            
        Returns:
            int: 経過日数
        """
        if birth_date > self.today:
            raise ValueError("誕生日は今日より前の日付である必要があります")
        
        return (self.today - birth_date).days
    
    def calculate_age(self, birth_date):
        """
        現在の年齢を計算
        
        Args:
            birth_date (date): 誕生日
            
        Returns:
            int: 年齢
        """
        if birth_date > self.today:
            raise ValueError("誕生日は今日より前の日付である必要があります")
        
        age = self.today.year - birth_date.year
        
        # 今年の誕生日がまだ来ていない場合は1歳引く
        if (self.today.month, self.today.day) < (birth_date.month, birth_date.day):
            age -= 1
        
        return age
    
    def calculate_days_until_next_birthday(self, birth_date):
        """
        次の誕生日までの日数を計算
        
        Args:
            birth_date (date): 誕生日
            
        Returns:
            int: 次の誕生日までの日数
        """
        # 今年の誕生日
        this_year_birthday = date(self.today.year, birth_date.month, birth_date.day)
        
        # 今年の誕生日がまだ来ていない場合
        if this_year_birthday >= self.today:
            next_birthday = this_year_birthday
        else:
            # 来年の誕生日
            next_birthday = date(self.today.year + 1, birth_date.month, birth_date.day)
        
        return (next_birthday - self.today).days
    
    def get_birthday_info(self, birth_date):
        """
        誕生日に関する詳細情報を取得
        
        Args:
            birth_date (date): 誕生日
            
        Returns:
            dict: 誕生日情報
        """
        if birth_date > self.today:
            raise ValueError("誕生日は今日より前の日付である必要があります")
        
        days_since_birth = self.calculate_days_since_birth(birth_date)
        age = self.calculate_age(birth_date)
        days_until_next = self.calculate_days_until_next_birthday(birth_date)
        
        # 誕生日が今日かどうか
        is_birthday_today = (self.today.month, self.today.day) == (birth_date.month, birth_date.day)
        
        # 誕生日が今年既に来たかどうか
        this_year_birthday = date(self.today.year, birth_date.month, birth_date.day)
        birthday_passed_this_year = this_year_birthday < self.today
        
        return {
            'birth_date': birth_date,
            'days_since_birth': days_since_birth,
            'age': age,
            'days_until_next_birthday': days_until_next,
            'is_birthday_today': is_birthday_today,
            'birthday_passed_this_year': birthday_passed_this_year,
            'this_year_birthday': this_year_birthday
        }
    
    def format_duration(self, days):
        """
        日数を年、月、日に変換して表示
        
        Args:
            days (int): 日数
            
        Returns:
            str: フォーマットされた期間
        """
        years = days // 365
        remaining_days = days % 365
        months = remaining_days // 30
        remaining_days = remaining_days % 30
        
        result = []
        if years > 0:
            result.append(f"{years}年")
        if months > 0:
            result.append(f"{months}ヶ月")
        if remaining_days > 0:
            result.append(f"{remaining_days}日")
        
        return "".join(result) if result else "0日"

def parse_date(date_string):
    """
    日付文字列を解析してdateオブジェクトに変換
    
    Args:
        date_string (str): 日付文字列 (YYYY-MM-DD または YYYY/MM/DD)
        
    Returns:
        date: 日付オブジェクト
    """
    # 複数の形式をサポート
    formats = ['%Y-%m-%d', '%Y/%m/%d', '%Y%m%d']
    
    for fmt in formats:
        try:
            return datetime.strptime(date_string, fmt).date()
        except ValueError:
            continue
    
    raise ValueError(f"日付の形式が正しくありません: {date_string}")

def main():
    """メイン関数"""
    print("🎂 誕生日計算プログラム")
    print("=" * 50)
    
    calculator = BirthdayCalculator()
    
    while True:
        try:
            print(f"\n今日の日付: {calculator.today.strftime('%Y年%m月%d日')}")
            print("\n誕生日を入力してください (例: 1990-01-15 または 1990/01/15 または 19900115)")
            print("終了するには 'q' を入力してください")
            
            user_input = input("\n誕生日: ").strip()
            
            if user_input.lower() == 'q':
                print("プログラムを終了します。")
                break
            
            if not user_input:
                print("❌ 誕生日を入力してください。")
                continue
            
            # 日付を解析
            birth_date = parse_date(user_input)
            
            # 誕生日情報を取得
            info = calculator.get_birthday_info(birth_date)
            
            # 結果を表示
            print("\n" + "=" * 50)
            print("📊 誕生日情報")
            print("=" * 50)
            print(f"🎂 誕生日: {info['birth_date'].strftime('%Y年%m月%d日')}")
            print(f"📅 今日: {calculator.today.strftime('%Y年%m月%d日')}")
            print(f"⏰ 経過日数: {info['days_since_birth']:,}日")
            print(f"📈 経過期間: {calculator.format_duration(info['days_since_birth'])}")
            print(f"🎈 現在の年齢: {info['age']}歳")
            
            if info['is_birthday_today']:
                print("🎉 お誕生日おめでとうございます！")
            else:
                print(f"🎁 次の誕生日まで: {info['days_until_next_birthday']}日")
                
                if info['days_until_next_birthday'] <= 30:
                    print("🎂 もうすぐ誕生日ですね！")
            
            # 追加情報
            print(f"\n📋 追加情報:")
            print(f"   - 今年の誕生日: {info['this_year_birthday'].strftime('%Y年%m月%d日')}")
            if info['birthday_passed_this_year']:
                print(f"   - 今年の誕生日は既に来ています")
            else:
                print(f"   - 今年の誕生日はまだ来ていません")
            
            # 特別な日数
            if info['days_since_birth'] % 1000 == 0:
                print(f"🎊 おめでとう！{info['days_since_birth']:,}日達成です！")
            elif info['days_since_birth'] % 100 == 0:
                print(f"🎉 {info['days_since_birth']:,}日達成です！")
            
        except ValueError as e:
            print(f"❌ エラー: {e}")
        except KeyboardInterrupt:
            print("\n\nプログラムを終了します。")
            break
        except Exception as e:
            print(f"❌ 予期しないエラーが発生しました: {e}")

def demo():
    """デモンストレーション関数"""
    print("🎂 誕生日計算プログラム - デモ")
    print("=" * 50)
    
    calculator = BirthdayCalculator()
    
    # サンプル誕生日
    sample_birthdays = [
        date(1990, 1, 15),
        date(1985, 6, 20),
        date(2000, 12, 25),
        date(1995, 3, 8)
    ]
    
    for birth_date in sample_birthdays:
        try:
            info = calculator.get_birthday_info(birth_date)
            
            print(f"\n📅 誕生日: {birth_date.strftime('%Y年%m月%d日')}")
            print(f"   ⏰ 経過日数: {info['days_since_birth']:,}日")
            print(f"   📈 経過期間: {calculator.format_duration(info['days_since_birth'])}")
            print(f"   🎈 現在の年齢: {info['age']}歳")
            print(f"   🎁 次の誕生日まで: {info['days_until_next_birthday']}日")
            
        except Exception as e:
            print(f"❌ エラー: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == 'demo':
        demo()
    else:
        main()
