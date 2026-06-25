
import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import time

class AutismMachine:
    """赤石科技荣誉出品 —— 自闭机 v6.6.6"""
    
    QUOTES = [
        "检测到社交信号...已屏蔽。",
        "正在计算你的自闭指数...CPU烧了。",
        "恭喜！你的自闭等级：传说级社恐。",
        "系统建议：今天别出门了。",
        "微信未读消息 99+，但你选择无视。",
        "电话响了...假装不在。",
        "你的自闭能量已充满，继续躺平吧。",
        "社交电量：0% ☠️",
        "经鉴定，你适合当一棵植物。",
        "检测结果：你上辈子是个路由器，只发信号不回应。",
        "自闭机提醒：距离上次出门已过72小时。",
        "系统诊断：你得了「消息已读不回综合症」。",
        "今日运势：宜自闭，忌社交。",
        "你的舒适圈半径：0.5米。",
        "AI建议：继续保持沉默，你很安全。",
        "赤石科技温馨提示：本机已上锁，社交功能已卸载。",
        "你已达到「社恐宗师」境界。",
        "警报！有人正朝你走来...建议立即装死。",
        "检测到眼神接触...已启动回避程序。",
        "本机判断：你对人类的兴趣值为负数。",
    ]
    
    EMOJIS = ["😶", "🫥", "😐", "🙃", "🫠", "😶‍🌫️", "🗿", "💀", "🤖", "👻"]
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("自闭机 v6.6.6 — 赤石科技")
        self.root.geometry("520x620")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")
        
        # 居中窗口
        self.root.update_idletasks()
        w, h = 520, 620
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        
        self.autism_level = 0
        self.click_count = 0
        self.running = False
        
        self.build_ui()
        
    def build_ui(self):
        bg = "#1a1a2e"
        fg = "#e0e0e0"
        accent = "#e94560"
        accent2 = "#0f3460"
        
        # 标题
        title_frame = tk.Frame(self.root, bg=bg)
        title_frame.pack(pady=(20, 5))
        
        tk.Label(
            title_frame, text="🔒 自 闭 机 🔒",
            font=("微软雅黑", 24, "bold"), fg=accent, bg=bg
        ).pack()
        
        tk.Label(
            title_frame, text="赤石科技 · 让每一次社交都变得不可能",
            font=("微软雅黑", 9), fg="#555", bg=bg
        ).pack()
        
        # 自闭程度显示区
        level_frame = tk.Frame(self.root, bg=bg)
        level_frame.pack(pady=10)
        
        self.level_label = tk.Label(
            level_frame, text="自闭程度: 0%",
            font=("微软雅黑", 14, "bold"), fg="#f0a500", bg=bg
        )
        self.level_label.pack()
        
        # 进度条
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "red.Horizontal.TProgressbar",
            troughcolor='#1a1a2e', background='#e94560',
            bordercolor='#1a1a2e', lightcolor='#e94560', darkcolor='#e94560'
        )
        
        self.progress = ttk.Progressbar(
            self.root, style="red.Horizontal.TProgressbar",
            length=420, maximum=100, mode='determinate'
        )
        self.progress.pack(pady=5)
        
        # 自闭标签
        self.tag_label = tk.Label(
            self.root, text="🏷 社会人",
            font=("微软雅黑", 11), fg="#888", bg=bg
        )
        self.tag_label.pack(pady=5)
        
        # 日志输出区
        log_frame = tk.Frame(self.root, bg="#0d0d1a", highlightbackground="#333", highlightthickness=1)
        log_frame.pack(pady=10, padx=30, fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(
            log_frame, height=12, width=55,
            bg="#0d0d1a", fg="#7fff7f", font=("Consolas", 10),
            wrap=tk.WORD, state=tk.DISABLED, borderwidth=0,
            relief="flat", padx=10, pady=10
        )
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # 控制按钮
        btn_frame = tk.Frame(self.root, bg=bg)
        btn_frame.pack(pady=15)
        
        self.main_btn = tk.Button(
            btn_frame, text="🔘 开始自闭",
            font=("微软雅黑", 14, "bold"),
            bg=accent, fg="white", activebackground="#c0392b",
            activeforeground="white", relief="flat",
            width=16, height=2, cursor="hand2",
            command=self.start_autism
        )
        self.main_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = tk.Button(
            btn_frame, text="🔄 重置",
            font=("微软雅黑", 10),
            bg=accent2, fg="white", activebackground="#0a2a4a",
            activeforeground="white", relief="flat",
            width=8, height=2, cursor="hand2",
            command=self.reset
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # 底部
        tk.Label(
            self.root, text="© 赤石科技 | 本产品不负责社交康复",
            font=("微软雅黑", 8), fg="#444", bg=bg
        ).pack(side=tk.BOTTOM, pady=8)
        
    def log(self, msg):
        self.log_text.config(state=tk.NORMAL)
        timestamp = time.strftime("[%H:%M:%S]")
        self.log_text.insert(tk.END, f"{timestamp} {msg}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def get_tag(self, level):
        if level < 20:
            return "🏷 社会人", "#888"
        elif level < 35:
            return "🏷 轻度社恐", "#aaffaa"
        elif level < 50:
            return "🏷 中度社恐", "#ffff00"
        elif level < 70:
            return "🏷 重度社恐", "#ffaa00"
        elif level < 90:
            return "🏷 究极社恐", "#ff6600"
        else:
            return "🏷 自闭之神 👑", "#ff0000"
    
    def update_display(self):
        self.level_label.config(text=f"自闭程度: {self.autism_level}%")
        self.progress['value'] = self.autism_level
        tag, color = self.get_tag(self.autism_level)
        self.tag_label.config(text=tag, fg=color)
    
    def start_autism(self):
        if self.running:
            return
        self.running = True
        self.click_count += 1
        
        # 更新按钮文字
        self.main_btn.config(
            text="⏳ 自闭中...",
            bg="#555", state=tk.DISABLED
        )
        
        # 在后台线程运行
        t = threading.Thread(target=self.autism_process, daemon=True)
        t.start()
    
    def autism_process(self):
        steps = random.randint(6, 10)
        increment = random.randint(8, 18)
        
        self.log("🧠 自闭机启动中...")
        time.sleep(0.8)
        self.log("📡 正在扫描社交信号...")
        time.sleep(0.6)
        self.log("❌ 未检测到任何社交意愿。")
        time.sleep(0.5)
        
        for i in range(steps):
            time.sleep(random.uniform(0.3, 0.8))
            delta = random.randint(3, increment)
            old = self.autism_level
            self.autism_level = min(100, self.autism_level + delta)
            
            quote = random.choice(self.QUOTES)
            emoji = random.choice(self.EMOJIS)
            self.root.after(0, lambda q=quote, e=emoji: self.log(f"{e} {q}"))
            self.root.after(0, self.update_display)
            
            if self.autism_level >= 100:
                break
        
        # 最终判定
        time.sleep(0.5)
        self.root.after(0, lambda: self.final_verdict())
    
    def final_verdict(self):
        self.log("─" * 45)
        
        if self.autism_level >= 100:
            ver = [
                "🏆 恭喜！你已完全自闭！",
                "📜 获得成就：「社交隔离完全体」",
                "🎖 赤石科技认证：你不需要任何人。",
                "💬 系统建议：可以删微信了。",
            ]
        elif self.autism_level >= 80:
            ver = [
                "😐 高度自闭倾向。",
                "📜 获得成就：「社恐大师」",
                "⚠️ 建议立即回家躺平。",
            ]
        elif self.autism_level >= 50:
            ver = [
                "🤔 中度自闭，尚存一丝社交本能。",
                "📜 获得成就：「选择性社恐」",
                "💡 还能救，但你可能不想被救。",
            ]
        else:
            ver = [
                "🙂 轻度自闭，你还是有救的。",
                "📜 获得成就：「正常人类（大概）」",
                "💡 多出门晒晒太阳吧。",
            ]
        
        for v in ver:
            self.log(v)
        
        self.log("─" * 45)
        self.log(f"📊 本轮自闭指数: {self.autism_level}%")
        self.log(f"🖱 累计自闭次数: {self.click_count}")
        self.log("=" * 45)
        
        # 满分彩蛋
        if self.autism_level >= 100 and self.click_count >= 3:
            self.root.after(500, self.easter_egg)
        
        self.running = False
        self.root.after(0, lambda: self.main_btn.config(
            text="🔘 继续自闭",
            bg="#e94560", state=tk.NORMAL
        ))
    
    def easter_egg(self):
        messagebox.showinfo(
            "🎉 彩蛋！",
            "赤石科技CEO发来贺电：\n\n"
            "「你是我们见过最自闭的用户！\n"
            "  特授予终身自闭VIP称号！」\n\n"
            "—— 赤石科技，让世界更自闭 🌍"
        )
    
    def reset(self):
        self.autism_level = 0
        self.click_count = 0
        self.progress['value'] = 0
        self.level_label.config(text="自闭程度: 0%")
        self.tag_label.config(text="🏷 社会人", fg="#888")
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.main_btn.config(
            text="🔘 开始自闭",
            bg="#e94560", state=tk.NORMAL
        )
        self.log("🔄 自闭机已重置，欢迎再次自闭。")
    
    def run(self):
        self.log("=" * 45)
        self.log("🔒 赤石科技 · 自闭机 v6.6.6 已就绪")
        self.log("📢 按「开始自闭」来检测你的自闭指数")
        self.log("=" * 45)
        self.root.mainloop()


if __name__ == "__main__":
    app = AutismMachine()
    app.run()
