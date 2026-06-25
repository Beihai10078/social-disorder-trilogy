
import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import time

class BanAntiAutismMachine:
    """赤石科技荣誉出品 —— 禁止不自闭机 v1.0.0"""
    
    ANTI_SOCIAL_ACTIONS = [
        "🤐 已帮你撤回刚发的消息。不用谢。",
        "📵 已自动开启「飞行模式」，断开所有联系。",
        "👻 已为你伪装「离线」状态，没人找得到你。",
        "🔇 已静音所有群聊，世界安静了。",
        "🚫 已拦截来电，对方听到「您拨打的用户已社恐」。",
        "📴 手机已自动关机，理由是「你需要独处」。",
        "🔒 房门已反锁，外卖放门口就好。",
        "🛑 已阻止你发朋友圈，配文太社牛了。",
        "🙈 已帮你删掉刚加的好友，社交圈-1。",
        "💤 已发送「我在睡觉」自动回复给所有人。",
        "📧 已归档所有未读邮件，眼不见为净。",
        "🗑 已清空聊天记录，社交痕迹抹除成功。",
        "🌑 已拉黑 3 个过于热情的联系人。",
        "⏰ 已取消所有约会安排，今日宜自闭。",
        "🔕 已开启「社恐屏障」，半径 500m 无人能靠近。",
    ]
    
    WARNINGS = [
        "⚠️ 检测到社交行为！危险！",
        "📡 监控到你在聊天！立即停止！",
        "🔴 社交超标！系统已介入！",
        "🚨 社牛警报！社牛警报！",
        "💢 你的社交频率过高，请立即自闭！",
        "📛 再发一条消息就自动注销你的账号！",
        "🆘 社交过度！启动强制自闭程序！",
    ]
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("禁止不自闭机 v1.0.0 — 赤石科技")
        self.root.geometry("560x660")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a0a2e")
        
        self.root.update_idletasks()
        w, h = 560, 660
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        
        self.autism_progress = 0       # 自闭进度（越高越自闭=系统越满意）
        self.violation_count = 0       # 违规次数
        self.running = False
        self.sanction_level = 0        # 制裁等级
        
        self.build_ui()
        
    def build_ui(self):
        bg = "#1a0a2e"
        accent = "#9b59b6"
        gold = "#f1c40f"
        danger = "#e74c3c"
        
        # 标题
        title_frame = tk.Frame(self.root, bg=bg)
        title_frame.pack(pady=(20, 5))
        
        tk.Label(
            title_frame, text="🟣 禁止不自闭 🟣",
            font=("微软雅黑", 22, "bold"), fg=accent, bg=bg
        ).pack()
        
        tk.Label(
            title_frame, text="赤石科技 · 强制自闭管理局",
            font=("微软雅黑", 9), fg="#555", bg=bg
        ).pack()
        
        # 自闭进度区（系统满意度）
        progress_frame = tk.Frame(self.root, bg=bg)
        progress_frame.pack(pady=10)
        
        self.progress_label = tk.Label(
            progress_frame, text="自闭进度: 0%",
            font=("微软雅黑", 14, "bold"), fg=gold, bg=bg
        )
        self.progress_label.pack()
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "purple.Horizontal.TProgressbar",
            troughcolor='#1a0a2e', background='#9b59b6',
            bordercolor='#1a0a2e', lightcolor='#9b59b6', darkcolor='#9b59b6'
        )
        
        self.progress = ttk.Progressbar(
            self.root, style="purple.Horizontal.TProgressbar",
            length=440, maximum=100, mode='determinate'
        )
        self.progress.pack(pady=5)
        
        # 状态
        self.status_label = tk.Label(
            self.root, text="🟢 危险！该用户正在社交！",
            font=("微软雅黑", 11), fg="#e74c3c", bg=bg
        )
        self.status_label.pack(pady=5)
        
        # 制裁等级
        self.sanction_label = tk.Label(
            self.root, text="制裁等级: 观察中",
            font=("微软雅黑", 10), fg="#888", bg=bg
        )
        self.sanction_label.pack(pady=2)
        
        # 日志区
        log_frame = tk.Frame(self.root, bg="#0f0520", highlightbackground="#3d1a6e", highlightthickness=1)
        log_frame.pack(pady=10, padx=25, fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(
            log_frame, height=13, width=58,
            bg="#0f0520", fg="#d4a0ff", font=("Consolas", 10),
            wrap=tk.WORD, state=tk.DISABLED, borderwidth=0,
            relief="flat", padx=10, pady=10
        )
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # 按钮
        btn_frame = tk.Frame(self.root, bg=bg)
        btn_frame.pack(pady=12)
        
        self.main_btn = tk.Button(
            btn_frame, text="🗣 炫耀社交",
            font=("微软雅黑", 14, "bold"),
            bg="#e74c3c", fg="white", activebackground="#c0392b",
            activeforeground="white", relief="flat",
            width=14, height=2, cursor="hand2",
            command=self.flaunt_social
        )
        self.main_btn.pack(side=tk.LEFT, padx=5)
        
        self.obey_btn = tk.Button(
            btn_frame, text="🤐 老实自闭",
            font=("微软雅黑", 10),
            bg="#27ae60", fg="white", activebackground="#1e8449",
            activeforeground="white", relief="flat",
            width=10, height=2, cursor="hand2",
            command=self.obey_autism
        )
        self.obey_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = tk.Button(
            btn_frame, text="🔄 重置",
            font=("微软雅黑", 10),
            bg="#3d1a6e", fg="white", activebackground="#2a0f4a",
            activeforeground="white", relief="flat",
            width=7, height=2, cursor="hand2",
            command=self.reset
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # 底部
        tk.Label(
            self.root, text="🔒 强制自闭管理局 · 社交即违法 | 赤石科技",
            font=("微软雅黑", 8), fg="#444", bg=bg
        ).pack(side=tk.BOTTOM, pady=8)
    
    def log(self, msg):
        self.log_text.config(state=tk.NORMAL)
        timestamp = time.strftime("[%H:%M:%S]")
        self.log_text.insert(tk.END, f"{timestamp} {msg}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def update_progress(self, value):
        self.autism_progress = min(100, value)
        self.progress['value'] = self.autism_progress
        
        if self.autism_progress < 20:
            status = "🟢 危险！该用户正在社交！"
            s_color = "#e74c3c"
            sanction = "制裁等级: 观察中"
        elif self.autism_progress < 40:
            status = "🟡 注意！社交行为减少中…"
            s_color = "#f39c12"
            sanction = "制裁等级: 口头警告"
        elif self.autism_progress < 60:
            status = "🟠 好转中，社交欲望消退。"
            s_color = "#e67e22"
            sanction = "制裁等级: 强制干预"
        elif self.autism_progress < 80:
            status = "🟣 良好！正在接近完美自闭。"
            s_color = "#9b59b6"
            sanction = "制裁等级: 全面封锁"
        elif self.autism_progress < 100:
            status = "🔵 优秀！几乎不社交了！"
            s_color = "#3498db"
            sanction = "制裁等级: 终极自闭"
        else:
            status = "🏆 完美！完全自闭达成！"
            s_color = "#f1c40f"
            sanction = "制裁等级: 自闭模范"
        
        self.progress_label.config(text=f"自闭进度: {self.autism_progress}%", fg=s_color)
        self.status_label.config(text=status, fg=s_color)
        self.sanction_label.config(text=sanction, fg=s_color)
    
    def flaunt_social(self):
        """炫耀社交——触发制裁"""
        if self.running:
            return
        self.running = True
        self.violation_count += 1
        
        self.main_btn.config(text="🗣 炫耀中...", bg="#555", state=tk.DISABLED)
        self.obey_btn.config(state=tk.DISABLED)
        
        t = threading.Thread(target=self.sanction_process, daemon=True)
        t.start()
    
    def sanction_process(self):
        self.log("🚨 检测到社交行为！")
        time.sleep(0.5)
        self.log("📡 监控确认：该用户正在炫耀社交能力！")
        time.sleep(0.4)
        self.log("⚖️ 强制自闭管理局已介入…")
        time.sleep(0.3)
        
        # 有多大概率弹窗
        will_popup = random.random() < 0.6
        
        for _ in range(random.randint(5, 9)):
            time.sleep(random.uniform(0.3, 0.6))
            gain = random.randint(6, 15)
            self.root.after(0, lambda v=self.autism_progress+gain: self.update_progress(v))
            
            action = random.choice(self.ANTI_SOCIAL_ACTIONS)
            self.root.after(0, lambda a=action: self.log(a))
            
            if self.autism_progress >= 100:
                break
        
        # 制裁弹窗
        if will_popup and self.violation_count >= 2:
            self.root.after(300, self.sanction_popup)
        
        self.root.after(0, lambda: self.log(f"📊 当前自闭进度: {self.autism_progress}%"))
        self.running = False
        self.root.after(0, lambda: self.main_btn.config(
            text="🗣 继续炫耀",
            bg="#e74c3c", state=tk.NORMAL
        ))
        self.root.after(0, lambda: self.obey_btn.config(state=tk.NORMAL))
        
        # 进度满分彩蛋
        if self.autism_progress >= 100:
            self.root.after(500, self.perfect_autism_easter)
    
    def sanction_popup(self):
        msg = random.choice([
            ("🚫 社交违规通知",
             "强制自闭管理局通知：\n\n"
             "你因「过度社交」被处以强制自闭处罚。\n"
             "请立即停止一切社交行为，包括但不限于：\n"
             "发消息、打电话、眼神接触、微笑。\n\n"
             "—— 违者将没收手机 72 小时。"),
            ("⚠️ 严重警告",
             "系统检测到你试图与他人交流！\n\n"
             "已自动执行以下操作：\n"
             "✅ 撤回消息 ×3\n"
             "✅ 关闭朋友圈\n"
             "✅ 伪装离线\n\n"
             "下次违规将永久注销社交账号。"),
            ("📛 最终警告",
             "你的社交违规次数已达上限！\n\n"
             "「禁止不自闭法」第 404 条：\n"
             "凡社交者，强制独处。\n\n"
             "请立即回到自闭状态，这是为你好。"),
        ])
        messagebox.showwarning(msg[0], msg[1])
    
    def perfect_autism_easter(self):
        messagebox.showinfo(
            "🏆 自闭模范",
            "强制自闭管理局发来表彰：\n\n"
            "「恭喜你达成完美自闭！\n"
            "  你是我们见过最听话的用户，\n"
            "  特授予『终身自闭权益』，\n"
            "  从此无人能打扰你。」\n\n"
            "—— 强制自闭管理局 局长：赤石科技"
        )
    
    def obey_autism(self):
        """老实自闭——系统满意的行为"""
        if self.running:
            return
        self.running = True
        
        self.obey_btn.config(text="🤐 自闭中...", bg="#555", state=tk.DISABLED)
        self.main_btn.config(state=tk.DISABLED)
        
        t = threading.Thread(target=self.obey_process, daemon=True)
        t.start()
    
    def obey_process(self):
        self.log("😌 用户选择老实自闭，明智之选。")
        time.sleep(0.5)
        self.log("👀 管理局正在监视你的自闭质量…")
        time.sleep(0.4)
        
        praises = [
            "👍 很好，继续保持沉默。",
            "🌟 你的自闭姿势非常标准！",
            "💯 完美自闭！系统为你点赞！",
            "🧘 自闭冥想中…已进入深度自闭状态。",
            "📖 正在阅读《自闭的艺术》第一章…",
            "🛏 建议躺平，这是最高级的自闭。",
            "🎧 推荐戴上耳机，隔绝一切社交噪音。",
            "🍜 点外卖选「放门口别敲门」模式。",
        ]
        
        for _ in range(random.randint(4, 6)):
            time.sleep(random.uniform(0.3, 0.7))
            gain = random.randint(10, 20)
            self.root.after(0, lambda v=self.autism_progress+gain: self.update_progress(v))
            
            praise = random.choice(praises)
            self.root.after(0, lambda p=praise: self.log(p))
        
        self.log(f"✅ 自闭修炼完成，进度 {self.autism_progress}%")
        self.running = False
        self.root.after(0, lambda: self.obey_btn.config(
            text="🤐 老实自闭",
            bg="#27ae60", state=tk.NORMAL
        ))
        self.root.after(0, lambda: self.main_btn.config(state=tk.NORMAL))
        
        if self.autism_progress >= 100:
            self.root.after(300, self.perfect_autism_easter)
    
    def reset(self):
        self.autism_progress = 0
        self.violation_count = 0
        self.sanction_level = 0
        self.progress['value'] = 0
        self.progress_label.config(text="自闭进度: 0%", fg="#e74c3c")
        self.status_label.config(text="🟢 危险！该用户正在社交！", fg="#e74c3c")
        self.sanction_label.config(text="制裁等级: 观察中", fg="#888")
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.main_btn.config(text="🗣 炫耀社交", bg="#e74c3c", state=tk.NORMAL)
        self.obey_btn.config(text="🤐 老实自闭", bg="#27ae60", state=tk.NORMAL)
        self.log("🔄 禁止不自闭机已重置，社交是最危险的举动。")
    
    def run(self):
        self.log("=" * 55)
        self.log("🟣 赤石科技 · 禁止不自闭机 v1.0.0 已就绪")
        self.log("🗣 「炫耀社交」= 触发制裁，强制自闭")
        self.log("🤐 「老实自闭」= 系统奖励，加速自闭")
        self.log("⚠️ 社交即违规，自闭即正义！")
        self.log("=" * 55)
        self.root.mainloop()


if __name__ == "__main__":
    app = BanAntiAutismMachine()
    app.run()
