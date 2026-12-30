# Python 与 C# 对照

| C# | Python | 用途 |
|---|---|---|
| string name = "基地"; | name: str = "基地" | 文本 |
| int hp = 100; | hp: int = 100 | 整数 |
| bool alive = true; | alive: bool = True | 布尔值，注意大小写 |
| alive ? "存活" : "死亡" | "存活" if alive else "死亡" | 将逻辑值转换为展示文本 |
| Debug.Log($"血量 {hp}"); | print(f"血量 {hp}") | 插值并输出 |

Python 类型注解供读者和类型检查器使用。解释器通常不会阻止把字符串重新赋给标注为 int 的名字。保留数字原值，输出时再添加单位，便于后续比较和统计。
## 展示函数
def format_job(job: Job) -> str 对应 C# 的 string FormatJob(Job job)。返回字符串便于独立测试。直接运行脚本时 __name__ 等于 "__main__"，导入模块时不会执行示例打印。
- list[Job] 对应 List<Job>，append 对应 Add，for 对应 foreach。空列表在条件中为假。
- input() 类似 Console.ReadLine()，strip() 类似 Trim()。int(text) 转换失败时捕获 ValueError。continue 进入下一轮循环，return 退出当前函数并返回结果。
