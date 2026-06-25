
import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import time

class AntiAutismMachine:
    """赤石科技荣誉出品 —— 禁止自闭机 v1.0.0"""
    
    SOCIAL_TASKS = [
        "📞 强制拨号：请立即给一位好友打电话！",
        "💬 微信轰炸：请在群里发一条消息！",
        "👋 强制社交：请对身边的人说「你好」！",
        "🚶 出门指令：请立刻出门走 500 步！",
        "📸 自拍任务：请拍一张自拍发朋友圈！",
        "🎤 社交挑战：请在公共场合大声唱歌！",
        "🤝 握手协议：请与最近的人握手 3 秒！",
        "🗣 演讲模式：请大声朗读本弹窗内容！",
        "🐱 搭讪训练：请对陌生人说「你的鞋很好看」！",
        "🍜 聚餐指令：请约一个人吃饭，现在！",
        "🕺 尬舞疗法：请原地跳舞 10 秒钟！",
        "✍️ 手写任务：请手写一封信寄给朋友！",
        "📢 广播模式：请大声说出「我爱社交」三遍！",
        "🧹 互助任务：请帮别人做一件小事！",
        "🎯 社交射击：请在评论区留一条善意的留言！",
    ]
    
    CURES = [
        "💉 注射「社交牛X症」疫苗中...",
        "⚡ 电击疗法启动！滋滋滋——",
        "🧪 正在配制「话痨药剂」...",
        "🔊 播放社交激励音频：「你！可以的！」",
        "🧠 脑内植入「社交芯片」中...",
        "🫧 喷洒「健谈喷雾」...",
        "🎭 加载「社牛人格」模组...",
        "📚 强制阅读《社交的一百种方法》...",
        "🏋️ 社交肌肉训练中...",
        "🎪 派遣至「广场舞治疗中心」...",
    ]
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("禁止自闭机 v1.0.0 — 赤石科技")
        self.root.geometry("560x660")
        self.root.resizable(False, False)
        self.root.configure(bg="#0d1b2a")
        
        self.root.update_idletasks()
        w, h = 560, 660
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        
        self.social_energy = 100  # 社交电量，越低越自闭
        self.treatment_count = 0
        self.running = False
        self.popup_chain_active = False  # 弹窗连招
        
        self.build_ui()
        
    def build_ui(self):
        bg = "#0d1b2a"
        accent = "#00b4d8"
        danger = "#e63946"
        warn = "#f4a261"
        
        # 标题
        title_frame = tk.Frame(self.root, bg=bg)
        title_frame.pack(pady=(20, 5))
        
        tk.Label(
            title_frame, text="🚫 禁 止 自 闭 🚫",
            font=("微软雅黑", 22, "bold"), fg=danger, bg=bg
        ).pack()
        
        tk.Label(
            title_frame, text="赤石科技 · 强制社交康复中心",
            font=("微软雅黑", 9), fg="#555", bg=bg
        ).pack()
        
        # 社交电量区
        energy_frame = tk.Frame(self.root, bg=bg)
        energy_frame.pack(pady=10)
        
        self.energy_label = tk.Label(
            energy_frame, text="社交电量: 100%",
            font=("微软雅黑", 14, "bold"), fg="#2ec4b6", bg=bg
        )
        self.energy_label.pack()
        
        # 进度条（反向：越低越红）
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "blue.Horizontal.TProgressbar",
            troughcolor='#0d1b2a', background='#00b4d8',
            bordercolor='#0d1b2a', lightcolor='#00b4d8', darkcolor='#00b4d8'
        )
        
        self.progress = ttk.Progressbar(
            self.root, style="blue.Horizontal.TProgressbar",
            length=440, maximum=100, mode='determinate'
        )
        self.progress.pack(pady=5)
        self.progress['value'] = 100
        
        # 状态标签
        self.status_label = tk.Label(
            self.root, text="⚡ 社交活跃中", font=("微软雅黑", 11),
            fg="#2ec4b6", bg=bg
        )
        self.status_label.pack(pady=5)
        
        # 日志区
        log_frame = tk.Frame(self.root, bg="#060e16", highlightbackground="#1b3a4b", highlightthickness=1)
        log_frame.pack(pady=10, padx=25, fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(
            log_frame, height=14, width=58,
            bg="#060e16", fg="#ff6b6b", font=("Consolas", 10),
            wrap=tk.WORD, state=tk.DISABLED, borderwidth=0,
            relief="flat", padx=10, pady=10
        )
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # 按钮
        btn_frame = tk.Frame(self.root, bg=bg)
        btn_frame.pack(pady=12)
        
        self.main_btn = tk.Button(
            btn_frame, text="😈 抗拒治疗",
            font=("微软雅黑", 14, "bold"),
            bg=danger, fg="white", activebackground="#b71c1c",
            activeforeground="white", relief="flat",
            width=14, height=2, cursor="hand2",
            command=self.resist_treatment
        )
        self.main_btn.pack(side=tk.LEFT, padx=5)
        
        self.heal_btn = tk.Button(
            btn_frame, text="💊 接受治疗",
            font=("微软雅黑", 10),
            bg="#2a9d8f", fg="white", activebackground="#1b6b60",
            activeforeground="white", relief="flat",
            width=10, height=2, cursor="hand2",
            command=self.accept_treatment
        )
        self.heal_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = tk.Button(
            btn_frame, text="🔄 重置",
            font=("微软雅黑", 10),
            bg="#1b3a4b", fg="white", activebackground="#0a1a2a",
            activeforeground="white", relief="flat",
            width=7, height=2, cursor="hand2",
            command=self.reset
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # 底部
        tk.Label(
            self.root, text="⚠ 警告：本机将不择手段强制社交 | 赤石科技",
            font=("微软雅黑", 8), fg="#444", bg=bg
        ).pack(side=tk.BOTTOM, pady=8)
    
    def log(self, msg):
        self.log_text.config(state=tk.NORMAL)
        timestamp = time.strftime("[%H:%M:%S]")
        self.log_text.insert(tk.END, f"{timestamp} {msg}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def update_energy(self, value):
        self.social_energy = max(0, value)
        self.progress['value'] = self.social_energy
        
        if self.social_energy > 70:
            color = "#2ec4b6"
            status = "⚡ 社交活跃中"
        elif self.social_energy > 40:
            color = "#f4a261"
            status = "⚠️ 社交电量告急"
        elif self.social_energy > 15:
            color = "#e76f51"
            status = "🆘 严重自闭倾向"
        else:
            color = "#e63946"
            status = "💀 社交濒死"
        
        self.energy_label.config(text=f"社交电量: {self.social_energy}%", fg=color)
        self.status_label.config(text=status, fg=color)
        
        # 进度条颜色动态调整
        if self.social_energy > 50:
            self.progress.configure(style="blue.Horizontal.TProgressbar")
        else:
            style = ttk.Style()
            style.configure(
                "red.Horizontal.TProgressbar",
                troughcolor='#0d1b2a', background='#e63946',
                bordercolor='#0d1b2a', lightcolor='#e63946', darkcolor='#e63946'
            )
            self.progress.configure(style="red.Horizontal.TProgressbar")
    
    def resist_treatment(self):
        """抗拒治疗——越抗拒越自闭"""
        if self.running:
            return
        self.running = True
        self.treatment_count += 1
        
        self.main_btn.config(text="😈 抗拒中...", bg="#555", state=tk.DISABLED)
        self.heal_btn.config(state=tk.DISABLED)
        
        t = threading.Thread(target=self.resist_process, daemon=True)
        t.start()
    
    def resist_process(self):
        self.log("🚫 用户正在抗拒治疗...")
        time.sleep(0.6)
        self.log("⚠️ 检测到强烈的自闭抵抗信号！")
        time.sleep(0.5)
        self.log("🔴 系统判定：该用户需要强制干预！")
        time.sleep(0.4)
        
        # 电量骤降
        for _ in range(random.randint(5, 8)):
            time.sleep(random.uniform(0.3, 0.6))
            drain = random.randint(8, 18)
            new_val = self.social_energy - drain
            self.root.after(0, lambda v=new_val: self.update_energy(v))
            
            cure = random.choice(self.CURES)
            self.root.after(0, lambda c=cure: self.log(c))
        
        # 强制社交任务弹窗
        self.root.after(0, lambda: self.force_social_task())
        
        time.sleep(0.3)
        self.running = False
        self.root.after(0, lambda: self.main_btn.config(
            text="😈 继续抗拒",
            bg="#e63946", state=tk.NORMAL
        ))
        self.root.after(0, lambda: self.heal_btn.config(state=tk.NORMAL))
        self.root.after(0, lambda: self.log(f"📊 当前社交电量: {self.social_energy}%"))
        
        # 电量过低触发弹窗轰炸
        if self.social_energy <= 20:
            self.root.after(300, lambda: self.popup_bombardment())
    
    def force_social_task(self):
        """强制弹出社交任务"""
        task = random.choice(self.SOCIAL_TASKS)
        self.log(f"📋 强制社交任务下达：{task}")
        messagebox.showwarning(
            "⚠️ 强制社交指令",
            f"{task}\n\n"
            f"当前社交电量：{self.social_energy}%\n"
            "—— 赤石科技禁止自闭委员会"
        )
    
    def popup_bombardment(self):
        """电量过低时弹窗轰炸"""
        if self.popup_chain_active:
            return
        self.popup_chain_active = True
        
        messages = [
            ("🚨 警告！", "你的社交电量已严重不足！\n再不社交就会……变成一棵植物！🌱"),
            ("📢 紧急通知", "赤石科技检测到你在逃避社交！\n系统即将启动「社牛轰炸模式」！"),
            ("💀 SOS", "社交电量仅剩 {}%，\n你即将失去「人类」身份认证！".format(self.social_energy)),
            ("🎪 最后通牒", "立即去社交！\n否则本机将自动帮你发朋友圈！"),
            ("🤖 系统公告", "禁止自闭法第66条：\n连续抗拒治疗者，强制参加广场舞。"),
        ]
        
        random.shuffle(messages)
        for title, msg in messages[:random.randint(2, 4)]:
            self.root.after(random.randint(300, 800), 
                lambda t=title, m=msg: messagebox.showwarning(t, m))
        
        self.root.after(2000, lambda: setattr(self, 'popup_chain_active', False))
    
    def accept_treatment(self):
        """接受治疗——恢复电量"""
        if self.running:
            return
        self.running = True
        
        self.heal_btn.config(text="💊 治疗中...", bg="#555", state=tk.DISABLED)
        self.main_btn.config(state=tk.DISABLED)
        
        t = threading.Thread(target=self.heal_process, daemon=True)
        t.start()
    
    def heal_process(self):
        self.log("💚 用户决定接受治疗，明智的选择！")
        time.sleep(0.5)
        self.log("🧑‍⚕️ 社交康复师已就位...")
        time.sleep(0.5)
        
        for _ in range(random.randint(4, 7)):
            time.sleep(random.uniform(0.3, 0.7))
            gain = random.randint(10, 20)
            new_val = min(100, self.social_energy + gain)
            self.root.after(0, lambda v=new_val: self.update_energy(v))
            
            tip = random.choice([
                "☀️ 阳光疗法：打开窗户深呼吸！",
                "🐕 宠物疗法：撸猫撸狗增加社交能量！",
                "🍵 茶话疗法：和朋友喝杯茶吧！",
                "🎵 音乐疗法：一起唱歌不怕社恐！",
                "🌿 自然疗法：去公园走走！",
                "📖 阅读疗法：看看别人怎么社交的！",
                "🏃 运动疗法：跑步释放社恐压力！",
            ])
            self.root.after(0, lambda t=tip: self.log(t))
        
        self.log(f"✅ 治疗完成！社交电量恢复至 {self.social_energy}%")
        
        if self.social_energy >= 90:
            self.log("🎉 恭喜！你已恢复社交能力！")
        
        self.running = False
        self.root.after(0, lambda: self.heal_btn.config(
            text="💊 接受治疗",
            bg="#2a9d8f", state=tk.NORMAL
        ))
        self.root.after(0, lambda: self.main_btn.config(state=tk.NORMAL))
    
    def reset(self):
        self.social_energy = 100
        self.treatment_count = 0
        self.progress['value'] = 100
        self.energy_label.config(text="社交电量: 100%", fg="#2ec4b6")
        self.status_label.config(text="⚡ 社交活跃中", fg="#2ec4b6")
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.main_btn.config(text="😈 抗拒治疗", bg="#e63946", state=tk.NORMAL)
        self.heal_btn.config(text="💊 接受治疗", bg="#2a9d8f", state=tk.NORMAL)
        self.log("🔄 禁止自闭机已重置，社交是一种美德！")
    
    def run(self):
        self.log("=" * 50)
        self.log("🚫 赤石科技 · 禁止自闭机 v1.0.0 已就绪")
        self.log("😈 「抗拒治疗」= 越抗拒越自闭 + 强制任务弹窗")
        self.log("💊 「接受治疗」= 恢复社交电量")
        self.log("⚠️ 电量过低将触发弹窗轰炸！")
        self.log("=" * 50)
        self.root.mainloop()


if __name__ == "__main__":
    app = AntiAutismMachine()
    app.run()
