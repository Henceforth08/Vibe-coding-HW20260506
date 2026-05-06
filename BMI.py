import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get()) / 100  # 將公分轉換為公尺
        bmi = weight / (height ** 2)
        result_label.config(text=f"BMI: {bmi:.2f}")
        
        if bmi < 18.5:
            category = "體重過輕"
            suggestion = "建議多攝取高熱量食物，並增加蛋白質攝取。"
        elif 18.5 <= bmi < 24:
            category = "正常範圍"
            suggestion = "保持目前的飲食與運動習慣，繼續維持健康。"
        elif 24 <= bmi < 27:
            category = "過重"
            suggestion = "建議減少高熱量食物攝取，並增加運動量。"
        else:
            category = "肥胖"
            suggestion = "建議諮詢營養師，制定健康的減重計畫。"
        
        messagebox.showinfo("BMI 結果", f"您的 BMI 是 {bmi:.2f}，屬於 {category}\n{suggestion}")
        suggestion_label.config(text=f"建議：{suggestion}")
        update_bmi_chart(bmi)
    except ValueError:
        messagebox.showerror("輸入錯誤", "請輸入有效的數字！")

def update_bmi_chart(bmi):
    # 使用 xkcd 模式
    with plt.xkcd():
        # 清空圖表
        ax.clear()
        
        # 定義 BMI 分布範圍
        categories = ['體重過輕', '正常範圍', '過重', '肥胖']
        values = [18.5, 24, 27, 40]  # BMI 範圍上限
        colors = ['blue', 'green', 'orange', 'red']
        
        # 繪製分布條形圖
        for i, value in enumerate(values):
            ax.barh(0, value, color=colors[i], left=(values[i-1] if i > 0 else 0), label=categories[i])
        
        # 繪製用戶的 BMI 值
        ax.axvline(x=bmi, color='black', linestyle='--', label=f'您的 BMI: {bmi:.2f}')
        
        # 設定圖表標籤
        ax.set_xlim(0, 40)
        ax.set_yticks([])
        ax.set_xlabel('BMI 值', fontsize=12)
        ax.legend(loc='upper left', fontsize=10)
        
        # 更新圖表
        canvas.draw()

# 建立主視窗
root = tk.Tk()
root.title("BMI 計算器 - 塗鴉風格")
root.configure(bg="#f0f0f0")  # 設定背景顏色

# 加入背景圖案
canvas_bg = tk.Canvas(root, width=600, height=400, bg="#f0f0f0", highlightthickness=0)
canvas_bg.grid(row=0, column=0, columnspan=2, rowspan=6)
canvas_bg.create_oval(50, 50, 150, 150, fill="#add8e6", outline="blue")  # 圓形
canvas_bg.create_rectangle(450, 50, 550, 150, fill="#ffcccb", outline="red")  # 方形
canvas_bg.create_text(300, 200, text="BMI 計算器", font=("Comic Sans MS", 24, "bold"), fill="purple")  # 標題文字

# 建立輸入欄位和標籤
tk.Label(root, text="體重 (公斤):", font=("Comic Sans MS", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10)
weight_entry = tk.Entry(root, font=("Comic Sans MS", 12))
weight_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="身高 (公分):", font=("Comic Sans MS", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10)
height_entry = tk.Entry(root, font=("Comic Sans MS", 12))
height_entry.grid(row=1, column=1, padx=10, pady=10)

# 建立按鈕
calculate_button = tk.Button(root, text="計算 BMI", font=("Comic Sans MS", 12), bg="#add8e6", command=calculate_bmi)
calculate_button.grid(row=2, column=0, columnspan=2, pady=10)

# 建立結果顯示標籤
result_label = tk.Label(root, text="BMI: ", font=("Comic Sans MS", 14), bg="#f0f0f0")
result_label.grid(row=3, column=0, columnspan=2, pady=10)

# 建立建議顯示標籤
suggestion_label = tk.Label(root, text="建議：", font=("Comic Sans MS", 12), bg="#f0f0f0", wraplength=400, justify="left")
suggestion_label.grid(row=4, column=0, columnspan=2, pady=10)

# 建立圖表區域
fig = Figure(figsize=(6, 2), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas_widget = canvas.get_tk_widget()
canvas_widget.grid(row=5, column=0, columnspan=2, pady=10)

# 啟動主迴圈
root.mainloop()