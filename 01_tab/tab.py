# 誕生日から今日までの経過日数を表示するプログラム
from datetime import datetime

birthday = input("誕生日を入力してください（YYYY-MM-DD形式）: ")
birthday = datetime.strptime(birthday, "%Y-%m-%d")
today = datetime.now()
days = (today - birthday).days
print(f"誕生日から今日までの経過日数は{days}日です。")