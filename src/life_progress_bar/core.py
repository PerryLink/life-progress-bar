"""核心计算逻辑"""
from datetime import datetime, date
from typing import Optional, Tuple


class LifeProgress:
    """人生进度计算器"""

    LIFE_EXPECTANCY = 80  # 预期寿命

    def __init__(self, birthdate: date):
        self.birthdate = birthdate
        self.today = date.today()

    def validate(self) -> Tuple[bool, str]:
        """验证出生日期"""
        if self.birthdate > self.today:
            return False, "出生日期不能是未来日期"

        age_years = (self.today - self.birthdate).days / 365.25
        if age_years > 120:
            return False, "出生日期过早(超过120岁)"

        return True, ""

    def calculate_age(self) -> float:
        """计算当前年龄(精确到天)"""
        days = (self.today - self.birthdate).days
        return days / 365.25

    def calculate_progress(self) -> float:
        """计算人生进度百分比"""
        age = self.calculate_age()
        return min((age / self.LIFE_EXPECTANCY) * 100, 100)

    def calculate_remaining_days(self) -> int:
        """计算剩余天数"""
        age = self.calculate_age()
        remaining_years = max(self.LIFE_EXPECTANCY - age, 0)
        return int(remaining_years * 365.25)

    def get_color(self) -> str:
        """根据进度返回颜色"""
        progress = self.calculate_progress()
        if progress < 50:
            return "green"
        elif progress < 75:
            return "yellow"
        else:
            return "red"

    def get_message(self) -> str:
        """根据进度返回扎心文案"""
        progress = self.calculate_progress()
        if progress < 25:
            return "人生才刚开始,好好珍惜!"
        elif progress < 50:
            return "青春正好,莫负韶华!"
        elif progress < 75:
            return "人生过半,时不我待!"
        elif progress < 90:
            return "余额不足,请珍惜每一天!"
        else:
            return "夕阳无限好,只是近黄昏..."


def parse_date(date_str: str) -> Tuple[Optional[date], str]:
    """解析日期字符串"""
    formats = ["%Y-%m-%d", "%Y/%m/%d", "%Y%m%d"]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).date(), ""
        except ValueError:
            continue

    return None, "日期格式错误,请使用 YYYY-MM-DD 格式"
