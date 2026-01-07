from mcp.server.fastmcp import FastMCP
from datetime import datetime, timedelta, timezone
import calendar

mcp = FastMCP("TimeConverter", host="0.0.0.0", port=8000)



def get_current_date():
    """
    获取当前北京时间（UTC+8）
    Returns:
        datetime: 包含北京时间时区信息的datetime对象
    """
    # 获取UTC时间并转换为北京时间
    utc_now = datetime.now(timezone.utc)
    beijing_time = utc_now.astimezone(timezone(timedelta(hours=8)))
    return beijing_time


def get_first_day_of_month(year, month):
    """获取某年某月的第一天"""
    # 验证参数有效性
    if not isinstance(year, int) or year < 1:
        raise ValueError("年份必须是正整数")
    
    if not isinstance(month, int) or month < 1 or month > 12:
        raise ValueError("月份必须是1到12之间的整数")
    
    try:
        return datetime(year, month, 1)
    except ValueError as e:
        # 这种情况理论上不会发生，因为参数已经验证过
        raise ValueError(f"无效的日期参数: 年={year}, 月={month}") from e




def get_last_day_of_month(year, month):
    """获取某年某月的最后一天"""
    # 参数验证
    if not isinstance(year, int) or not isinstance(month, int):
        raise TypeError("年份和月份必须是整数")
    
    if year < 1 or year > 9999:
        raise ValueError("年份必须在1-9999范围内")
    
    if month < 1 or month > 12:
        raise ValueError("月份必须在1-12范围内")
    
    try:
        _, last_day = calendar.monthrange(year, month)
        return datetime(year, month, last_day)
    except ValueError as e:
        raise ValueError(f"无效的日期: {year}-{month}") from e

def get_first_day_of_quarter(year, quarter):
    """获取某年某季度的第一天"""
    start_month = (quarter - 1) * 3 + 1
    return datetime(year, start_month, 1)

def get_last_day_of_quarter(year, quarter):
    """获取某年某季度的最后一天"""
    end_month = quarter * 3
    return get_last_day_of_month(year, end_month)

def get_week_range(date, weeks_ago=0):
    """获取指定周的日期范围（周一到周日）"""
    target_date = date - timedelta(weeks=weeks_ago)
    # 计算本周一
    monday = target_date - timedelta(days=target_date.weekday())
    # 计算本周日
    sunday = monday + timedelta(days=6)
    return monday, sunday

def get_weekend_range(date, weeks_ago=0):
    """获取指定周末的日期范围（周六到周日）"""
    target_date = date - timedelta(weeks=weeks_ago)
    # 计算上周六
    saturday = target_date - timedelta(days=target_date.weekday() + 6)
    # 计算上周日
    sunday = saturday + timedelta(days=1)
    return saturday, sunday

def get_quarter_range(year, quarter):
    """获取指定季度的日期范围"""
    start_date = get_first_day_of_quarter(year, quarter)
    end_date = get_last_day_of_quarter(year, quarter)
    return start_date, end_date

# ==================== 基础时间点工具 ====================
@mcp.tool()
def get_today() -> str:
    """获取今天的日期（YYYY-MM-DD）"""
    return get_current_date().strftime("%Y-%m-%d")

@mcp.tool()
def get_tomorrow() -> str:
    """获取明天的日期（YYYY-MM-DD）"""
    return (get_current_date() + timedelta(days=1)).strftime("%Y-%m-%d")

@mcp.tool()
def get_day_after_tomorrow() -> str:
    """获取后天的日期（YYYY-MM-DD）"""
    return (get_current_date() + timedelta(days=2)).strftime("%Y-%m-%d")

@mcp.tool()
def get_yesterday() -> str:
    """获取昨天的日期（YYYY-MM-DD）"""
    return (get_current_date() - timedelta(days=1)).strftime("%Y-%m-%d")

@mcp.tool()
def get_day_before_yesterday() -> str:
    """获取前天的日期（YYYY-MM-DD）"""
    return (get_current_date() - timedelta(days=2)).strftime("%Y-%m-%d")

@mcp.tool()
def get_first_day_of_current_month() -> str:
    """获取本月第一天（YYYY-MM-DD）"""
    today = get_current_date()
    return get_first_day_of_month(today.year, today.month).strftime("%Y-%m-%d")

@mcp.tool()
def get_last_day_of_current_month() -> str:
    """获取本月最后一天（YYYY-MM-DD）"""
    today = get_current_date()
    return get_last_day_of_month(today.year, today.month).strftime("%Y-%m-%d")

# ==================== 周级表达工具 ====================
@mcp.tool()
def get_last_week() -> str:
    """获取上周日期范围（周一到周日）"""
    start, end = get_week_range(get_current_date(), weeks_ago=1)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_last_weekend() -> str:
    """获取上周末日期范围（周六到周日）"""
    start, end = get_weekend_range(get_current_date(), weeks_ago=1)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_last_two_weeks() -> str:
    """获取上上周日期范围（周一到周日）"""
    start, end = get_week_range(get_current_date(), weeks_ago=2)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_next_week() -> str:
    """获取下周日期范围（周一到周日）"""
    start, end = get_week_range(get_current_date(), weeks_ago=-1)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_current_weekend() -> str:
    """获取本周末日期范围（周六到周日）"""
    start, end = get_weekend_range(get_current_date(), weeks_ago=0)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

# ==================== 月级表达工具 ====================
@mcp.tool()
def get_last_month() -> str:
    """获取上个月日期范围"""
    today = get_current_date()
    if today.month == 1:
        last_month = 12
        last_year = today.year - 1
    else:
        last_month = today.month - 1
        last_year = today.year
    start = get_first_day_of_month(last_year, last_month)
    end = get_last_day_of_month(last_year, last_month)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_current_month() -> str:
    """获取本月日期范围"""
    today = get_current_date()
    start = get_first_day_of_month(today.year, today.month)
    end = get_last_day_of_month(today.year, today.month)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_next_month() -> str:
    """获取下个月日期范围"""
    today = get_current_date()
    if today.month == 12:
        next_month = 1
        next_year = today.year + 1
    else:
        next_month = today.month + 1
        next_year = today.year
    start = get_first_day_of_month(next_year, next_month)
    end = get_last_day_of_month(next_year, next_month)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_last_two_months() -> str:
    """获取上上个月日期范围"""
    today = get_current_date()
    if today.month <= 2:
        last_two_month = 12 + (today.month - 2)
        last_two_year = today.year - 1
    else:
        last_two_month = today.month - 2
        last_two_year = today.year
    start = get_first_day_of_month(last_two_year, last_two_month)
    end = get_last_day_of_month(last_two_year, last_two_month)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

# ==================== 季度级表达工具 ====================
@mcp.tool()
def get_current_quarter() -> str:
    """获取本季度日期范围"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    start, end = get_quarter_range(today.year, quarter)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_last_quarter() -> str:
    """获取上季度日期范围"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    if quarter == 1:
        last_quarter = 4
        last_year = today.year - 1
    else:
        last_quarter = quarter - 1
        last_year = today.year
    start, end = get_quarter_range(last_year, last_quarter)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_next_quarter() -> str:
    """获取下季度日期范围"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    if quarter == 4:
        next_quarter = 1
        next_year = today.year + 1
    else:
        next_quarter = quarter + 1
        next_year = today.year
    start, end = get_quarter_range(next_year, next_quarter)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_quarter_start() -> str:
    """获取本季度开始日期（YYYY-MM-DD）"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    start = get_first_day_of_quarter(today.year, quarter)
    return start.strftime("%Y-%m-%d")

@mcp.tool()
def get_quarter_end() -> str:
    """获取本季度结束日期（YYYY-MM-DD）"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    end = get_last_day_of_quarter(today.year, quarter)
    return end.strftime("%Y-%m-%d")

# ==================== 年级表达工具 ====================
@mcp.tool()
def get_last_year() -> str:
    """获取去年日期范围（1月1日到12月31日）"""
    last_year = get_current_date().year - 1
    start = datetime(last_year, 1, 1)
    end = datetime(last_year, 12, 31)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_current_year() -> str:
    """获取今年日期范围（1月1日到12月31日）"""
    current_year = get_current_date().year
    start = datetime(current_year, 1, 1)
    end = datetime(current_year, 12, 31)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

@mcp.tool()
def get_next_year() -> str:
    """获取明年日期范围（1月1日到12月31日）"""
    next_year = get_current_date().year + 1
    start = datetime(next_year, 1, 1)
    end = datetime(next_year, 12, 31)
    return f"{start.strftime('%Y-%m-%d')}到{end.strftime('%Y-%m-%d')}"

# ==================== 特殊表达工具 ====================
@mcp.tool()
def get_current_year_start() -> str:
    """获取今年开始日期（YYYY-MM-DD）"""
    current_year = get_current_date().year
    return datetime(current_year, 1, 1).strftime("%Y-%m-%d")

@mcp.tool()
def get_current_year_end() -> str:
    """获取今年结束日期（YYYY-MM-DD）"""
    current_year = get_current_date().year
    return datetime(current_year, 12, 31).strftime("%Y-%m-%d")

@mcp.tool()
def get_current_quarter_start() -> str:
    """获取本季度开始日期（YYYY-MM-DD）"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    return get_first_day_of_quarter(today.year, quarter).strftime("%Y-%m-%d")

@mcp.tool()
def get_current_quarter_end() -> str:
    """获取本季度结束日期（YYYY-MM-DD）"""
    today = get_current_date()
    quarter = (today.month - 1) // 3 + 1
    return get_last_day_of_quarter(today.year, quarter).strftime("%Y-%m-%d")

@mcp.tool()
def get_month_first_week() -> str:
    """获取本月第一周日期范围（周一到周日）"""
    today = get_current_date()
    first_day = get_first_day_of_month(today.year, today.month)
    # 计算本月第一周（包含1号的周）
    week_start = first_day - timedelta(days=first_day.weekday())
    week_end = week_start + timedelta(days=6)
    return f"{week_start.strftime('%Y-%m-%d')}到{week_end.strftime('%Y-%m-%d')}"


# ==================== 新增功能：农历转换 ====================
@mcp.tool()
def get_lunar_date(date_str: str) -> str:
    """公历转农历（输入格式：YYYY-MM-DD）"""
    try:
        solar_date = datetime.strptime(date_str, "%Y-%m-%d")
        lunar_date = chinese_calendar.lunar_date(solar_date.year, solar_date.month, solar_date.day)
        return f"{lunar_date.lunar_month}月{lunar_date.lunar_day}日（农历）"
    except Exception as e:
        return f"错误：{str(e)} - 请检查日期格式（YYYY-MM-DD）"

@mcp.tool()
def get_solar_date(lunar_date_str: str) -> str:
    """农历转公历（输入格式：YYYY年MM月DD日）"""
    try:
        # 提取农历日期
        lunar_year = int(lunar_date_str[:4])
        lunar_month = int(lunar_date_str[5:7])
        lunar_day = int(lunar_date_str[8:10])
        
        # 转换为公历
        solar_date = chinese_calendar.solar_date(lunar_year, lunar_month, lunar_day)
        return solar_date.strftime("%Y-%m-%d")
    except Exception as e:
        return f"错误：{str(e)} - 请检查农历日期格式（YYYY年MM月DD日）"

# ==================== 新增功能：节假日识别 ====================
@mcp.tool()
def get_holidays(start_date: str, end_date: str) -> str:
    """获取指定时间段内的法定节假日（输入格式：YYYY-MM-DD）"""
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        # 获取所有节假日
        holidays = []
        current = start
        while current <= end:
            if chinese_calendar.is_holiday(current) or chinese_calendar.is_workday(current):
                # 获取节日名称
                holiday_name = chinese_calendar.get_holiday_name(current)
                holidays.append(f"{current.strftime('%Y-%m-%d')}：{holiday_name}")
            current += timedelta(days=1)
        
        if not holidays:
            return "该时间段内无法定节假日"
        return "节假日列表：\n" + "\n".join(holidays)
    except Exception as e:
        return f"错误：{str(e)} - 请检查日期格式（YYYY-MM-DD）"

# ==================== 新增功能：多时区转换 ====================
@mcp.tool()
def convert_timezone(date_str: str, from_tz: str, to_tz: str) -> str:
    """多时区转换（输入格式：YYYY-MM-DD HH:MM:SS）"""
    try:
        # 解析输入日期
        dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        
        # 设置源时区
        from_zone = ZoneInfo(from_tz)
        dt = dt.replace(tzinfo=from_zone)
        
        # 转换为目标时区
        to_zone = ZoneInfo(to_tz)
        dt_converted = dt.astimezone(to_zone)
        
        return dt_converted.strftime("%Y-%m-%d %H:%M:%S %Z")
    except Exception as e:
        return f"错误：{str(e)} - 时区格式错误（如Asia/Shanghai, America/New_York）"

# ==================== 新增功能：时间格式化 ====================
@mcp.tool()
def format_date(date_str: str, format_str: str = "%Y年%m月%d日") -> str:
    """日期格式化（输入格式：YYYY-MM-DD）"""
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime(format_str)
    except Exception as e:
        return f"错误：{str(e)} - 日期格式错误（YYYY-MM-DD）"

# ==================== 新增功能：时间差计算 ====================
@mcp.tool()
def calculate_date_difference(start_date: str, end_date: str) -> str:
    """计算两个日期之间的时间差（输入格式：YYYY-MM-DD）"""
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        delta = end - start
        days = delta.days
        hours = delta.seconds // 3600
        minutes = (delta.seconds % 3600) // 60
        
        return f"时间差：{days}天 {hours}小时 {minutes}分钟"
    except Exception as e:
        return f"错误：{str(e)} - 日期格式错误（YYYY-MM-DD）"




if __name__ == "__main__":
    mcp.run(transport ="streamable-http")