import tkinter as tk
import random
import threading

# 定义鼓励和温暖的话语列表
encouraging_messages = [
    "你很棒！继续加油！",
    "爱你老妈，明天见！",
    "每一天都是新的开始！",
    "坚持就是胜利！",
    "相信自己，你能做到！",
    "你已经很接近成功了！",
    "不要放弃，你比你想象的更强大！",
    "每天进步一点点，未来会更好！",
    "微笑面对每一天，你是最好的！",
    "多喝热水，保持温暖！",
    "照顾好自己，别太累！",
    "无论多忙，记得休息一下！",
    "你值得拥有一切美好！",
    "不管遇到什么，保持乐观！",
    "生活需要勇气，继续前行！"
]

# 弹出一个小窗口
def create_popup():
    # 创建一个新的窗口
    popup = tk.Toplevel()
    popup.geometry("250x100")  # 小一些的窗口
    popup.title("passion")

    # 设置随机位置
    screen_width = popup.winfo_screenwidth()
    screen_height = popup.winfo_screenheight()
    x = random.randint(0, screen_width - 250)
    y = random.randint(0, screen_height - 100)
    popup.geometry(f"+{x}+{y}")

    # 设置随机背景颜色
    colors = ["#FF6347", "#7FFF00", "#00BFFF", "#FFD700", "#FF69B4", "#ADFF2F", "#FF1493", "#00FA9A"]
    popup.config(bg=random.choice(colors))

    # 随机选择一条鼓励的话
    message = random.choice(encouraging_messages)

    # 显示温暖的话语
    label = tk.Label(popup, text=message, font=("Helvetica", 12), fg="white", bg=random.choice(colors))
    label.pack(fill="both", expand=True)

# 弹出多个小窗口
def pop_messages():
    while True:
        create_popup()
        # 每隔1秒弹出一个新的小窗口
        time.sleep(0.5)

# 使用线程来控制弹窗的频率
import time

def start_popup_thread():
    # 在独立的线程中运行弹窗
    thread = threading.Thread(target=pop_messages)
    thread.daemon = True
    thread.start()

# 创建主窗口
root = tk.Tk()
root.withdraw()  # 隐藏主窗口

# 启动弹窗线程
start_popup_thread()

# 保持程序运行
root.mainloop()
