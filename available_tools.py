#工具管理文件

from get_weather import get_weather
from get_attraction import get_attraction
# 将所有工具函数放入一部字典，方便后续调用
available_tools = {
    "get_weather": get_weather,
    "get_attraction": get_attraction,
}