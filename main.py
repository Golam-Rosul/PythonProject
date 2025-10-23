import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

LOGO_PATH = "logo.png"
INNER_WIDTH = 700  # centered width for calculator content

# -------------------- Heart Article Content --------------------
ARTICLE_TEXT = """❤️ Heart Health Awareness: Understanding, Preventing, and Living Better
1. Introduction

Heart disease is one of the leading causes of death worldwide. Millions of people die each year due to heart-related conditions, many of which could have been prevented through awareness, healthy habits, and timely medical care. Understanding how the heart works, what puts it at risk, and what you can do to protect it is the first step toward a healthier life.

বাংলা অনুবাদ:
হৃদরোগ বর্তমানে সারা বিশ্বের অন্যতম প্রধান মৃত্যুর কারণ। প্রতি বছর লক্ষ লক্ষ মানুষ হৃদযন্ত্রজনিত সমস্যায় মারা যান — অথচ এই রোগগুলোর অনেকটাই সচেতনতা, স্বাস্থ্যকর অভ্যাস এবং সময়মতো চিকিৎসার মাধ্যমে প্রতিরোধ করা সম্ভব। হৃদপিণ্ড কীভাবে কাজ করে, কোন কারণগুলো এটিকে ঝুঁকির মুখে ফেলে, এবং কীভাবে নিজের হৃদয়কে সুরক্ষিত রাখা যায় — তা জানা একটি সুস্থ জীবনের প্রথম ধাপ।

2. What is Heart Disease?

Heart disease, or cardiovascular disease (CVD), refers to a group of disorders that affect the heart and blood vessels. These include:

Coronary heart disease – narrowing of blood vessels that supply the heart, often leading to heart attacks.

Cerebrovascular disease – affecting blood flow to the brain, leading to strokes.

Rheumatic heart disease – caused by damage to heart valves after rheumatic fever.

Congenital heart disease – structural defects of the heart present from birth.

বাংলা অনুবাদ:
হৃদরোগ বা কার্ডিওভাসকুলার রোগ (CVD) হলো এমন একটি গোষ্ঠীর রোগ যা হৃদপিণ্ড এবং রক্তনালিকে প্রভাবিত করে। এর মধ্যে রয়েছে:

করোনারি হার্ট ডিজিজ – হৃদযন্ত্রে রক্ত সরবরাহকারী নালির সংকোচন, যা হার্ট অ্যাটাকের কারণ হতে পারে।

সেরিব্রোভাসকুলার ডিজিজ – মস্তিষ্কে রক্ত প্রবাহ বাধাগ্রস্ত হওয়া, যা স্ট্রোকের কারণ হয়।

রিউম্যাটিক হার্ট ডিজিজ – রিউম্যাটিক জ্বরে আক্রান্ত হওয়ার পর হৃদযন্ত্রের ভালভ ক্ষতিগ্রস্ত হওয়া।

কনজেনিটাল হার্ট ডিজিজ – জন্মগতভাবে হৃদযন্ত্রের গঠনের ত্রুটি।

3. Global Situation

According to the World Health Organization (WHO), cardiovascular diseases are responsible for approximately 18–19 million deaths every year, representing one-third of all global deaths. Over 75% of these occur in low- and middle-income countries.
This shows that heart disease is not only a medical issue but also a social and economic one.

বাংলা অনুবাদ:
বিশ্ব স্বাস্থ্য সংস্থা (WHO)-এর তথ্য অনুযায়ী, প্রতি বছর প্রায় ১৮–১৯ মিলিয়ন মানুষ হৃদরোগে মারা যায়, যা মোট মৃত্যুর প্রায় এক-তৃতীয়াংশ। এর মধ্যে প্রায় ৭৫% মৃত্যু ঘটে নিম্ন ও মধ্যম আয়ের দেশে।
এটি প্রমাণ করে যে হৃদরোগ শুধু একটি চিকিৎসাগত সমস্যা নয়, বরং একটি সামাজিক ও অর্থনৈতিক সমস্যা।

4. Causes and Risk Factors

Heart disease often develops silently over time due to unhealthy habits and conditions that damage blood vessels. Major risk factors include:

Behavioral Factors

Unhealthy diet (too much salt, sugar, saturated & trans fats)

Physical inactivity or sedentary lifestyle

Tobacco use

Excessive alcohol consumption

Biological and Medical Factors

High blood pressure

High cholesterol

Diabetes or high blood sugar

Overweight or obesity

Environmental and Social Factors

Air pollution

Stress and lack of sleep

Limited access to healthcare

Unhealthy urban lifestyles

বাংলা অনুবাদ:
হৃদরোগ ধীরে ধীরে গড়ে ওঠে — সাধারণত অস্বাস্থ্যকর জীবনযাপন ও রক্তনালির ক্ষতির কারণে। প্রধান ঝুঁকি উপাদানগুলো হলো:

আচরণগত কারণ

অস্বাস্থ্যকর খাদ্যাভ্যাস (অতিরিক্ত লবণ, চিনি, স্যাচুরেটেড ও ট্রান্স ফ্যাট)

শারীরিক নিষ্ক্রিয়তা

তামাক ব্যবহার

অতিরিক্ত অ্যালকোহল সেবন

জৈবিক ও চিকিৎসাগত কারণ

উচ্চ রক্তচাপ

উচ্চ কোলেস্টেরল

ডায়াবেটিস বা রক্তে অতিরিক্ত চিনি

অতিরিক্ত ওজন বা স্থূলতা

পরিবেশগত ও সামাজিক কারণ

বায়ু দূষণ

মানসিক চাপ ও ঘুমের অভাব

চিকিৎসাসেবার অভাব

অস্বাস্থ্যকর নগরজীবন

5. Common Symptoms of Heart Attack and Stroke
Heart Attack

Chest pain, pressure, or discomfort

Pain spreading to arms, shoulder, jaw, or back

Shortness of breath

Nausea, sweating, or dizziness

Women may experience fatigue, nausea, or back/jaw pain instead of chest pain.

Stroke

Sudden weakness or numbness (especially one side of body)

Sudden confusion or trouble speaking

Blurred vision or loss of sight

Loss of balance or coordination

Sudden severe headache

বাংলা অনুবাদ:

হার্ট অ্যাটাকের লক্ষণ

বুকে ব্যথা, চাপ বা অস্বস্তি

ব্যথা হাত, কাঁধ, চোয়াল বা পিঠে ছড়িয়ে পড়া

শ্বাসকষ্ট

বমি বমি ভাব, ঘাম বা মাথা ঘোরা

নারীদের ক্ষেত্রে ক্লান্তি, বমি ভাব বা পিঠ/চোয়ালে ব্যথা বেশি দেখা যায়।

স্ট্রোকের লক্ষণ

হঠাৎ দুর্বলতা বা অবশ ভাব (বিশেষ করে শরীরের এক পাশে)

কথা জড়িয়ে যাওয়া বা বুঝতে সমস্যা

ঝাপসা দেখা বা দৃষ্টিশক্তি হারানো

ভারসাম্য হারানো

হঠাৎ তীব্র মাথাব্যথা

6. Prevention and Heart-Healthy Habits
Healthy Lifestyle

Eat plenty of fruits, vegetables, legumes, whole grains, and healthy fats.

Reduce salt, sugar, and saturated fat intake.

Exercise at least 30 minutes a day (walking, cycling, swimming).

Avoid tobacco completely.

Limit alcohol.

Get regular health checkups (blood pressure, cholesterol, blood sugar, weight).

Manage Stress and Sleep

Practice meditation, yoga, or deep breathing.

Maintain regular sleep (7–8 hours per night).

বাংলা অনুবাদ:

স্বাস্থ্যকর জীবনযাপন

প্রতিদিন ফল, শাকসবজি, ডাল, পূর্ণ শস্য ও স্বাস্থ্যকর চর্বি খাওয়া।

লবণ, চিনি ও তেল কমানো।

প্রতিদিন অন্তত ৩০ মিনিট হাঁটা, সাইক্লিং বা ব্যায়াম করা।

তামাক সম্পূর্ণভাবে বর্জন করা।

অ্যালকোহল সীমিত করা।

নিয়মিত স্বাস্থ্য পরীক্ষা করা (রক্তচাপ, কোলেস্টেরল, রক্তে চিনি, ওজন)।

মানসিক চাপ ও ঘুম নিয়ন্ত্রণ

ধ্যান, যোগব্যায়াম বা গভীর শ্বাস-প্রশ্বাসের অনুশীলন করা।

নিয়মিত ও পর্যাপ্ত ঘুম নিশ্চিত করা (৭–৮ ঘণ্টা প্রতি রাতে)।

7. Emergency Response

If you suspect a heart attack or stroke, act immediately — every minute counts.

Call emergency services or go to the nearest hospital right away.

Do not ignore or wait for the symptoms to pass.

Early treatment saves lives and reduces long-term damage.

বাংলা অনুবাদ:
যদি হার্ট অ্যাটাক বা স্ট্রোকের সন্দেহ হয়, অবিলম্বে পদক্ষেপ নিন — প্রতিটি মিনিট গুরুত্বপূর্ণ।

দ্রুত জরুরি পরিষেবায় ফোন করুন বা নিকটস্থ হাসপাতালে যান।

লক্ষণগুলো উপেক্ষা করবেন না বা নিজে থেকে চলে যাওয়ার অপেক্ষা করবেন না।

সময়মতো চিকিৎসা জীবন বাঁচায় এবং স্থায়ী ক্ষতি কমায়।

8. Final Message

Most heart diseases are preventable. Small, consistent changes in daily habits — healthy eating, regular movement, and stress control — can make a big difference. Awareness is the key: knowing the symptoms, recognizing risks, and acting early can save countless lives.

বাংলা অনুবাদ:
বেশিরভাগ হৃদরোগ প্রতিরোধযোগ্য। প্রতিদিনের জীবনে ছোট ছোট ইতিবাচক পরিবর্তন — যেমন স্বাস্থ্যকর খাদ্যাভ্যাস, নিয়মিত ব্যায়াম ও মানসিক চাপ নিয়ন্ত্রণ — হৃদয়কে সুস্থ রাখে। সচেতনতা সবচেয়ে বড় শক্তি: লক্ষণ জানা, ঝুঁকি চিনতে পারা এবং দ্রুত ব্যবস্থা নেওয়া অসংখ্য প্রাণ বাঁচাতে পারে।"""

# -------------------- Main App --------------------
class RubiApp:
    def __init__(self, root):
        self.root = root
        root.title("RUBI — Heart Health & Risk Checker")
        window_w, window_h = 920, 760
        root.geometry(f"{window_w}x{window_h}")
        root.minsize(360, 520)
        root.config(bg="#0d1b2a")

        # Center window on screen
        root.update_idletasks()
        ws = root.winfo_screenwidth()
        hs = root.winfo_screenheight()
        x = int((ws / 2) - (window_w / 2))
        y = int((hs / 2) - (window_h / 2))
        root.geometry(f"{window_w}x{window_h}+{x}+{y}")

        # --- Top: logo & title ---
        top = tk.Frame(root, bg="#0d1b2a")
        top.pack(fill="x", pady=(8, 4))

        if os.path.exists(LOGO_PATH):
            try:
                img = Image.open(LOGO_PATH)
                img.thumbnail((100, 100))
                logo_img = ImageTk.PhotoImage(img)
                logo_lbl = tk.Label(top, image=logo_img, bg="#0d1b2a")
                logo_lbl.image = logo_img
                logo_lbl.pack(pady=2)
                try:
                    root.iconphoto(False, logo_img)
                except Exception:
                    pass
            except Exception:
                pass

        subtitle = tk.Label(top, text="Heart Health & Risk Checker",
                            font=("Arial", 12), fg="#adb5bd", bg="#0d1b2a")
        subtitle.pack()

        # --- Notebook (Tabs) ---
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill="both", padx=12, pady=12)

        # Article Tab
        self.article_tab = tk.Frame(self.notebook, bg="#0d1b2a")
        self.notebook.add(self.article_tab, text="Article")

        # Calculator Tab
        self.calc_tab = tk.Frame(self.notebook, bg="#0d1b2a")
        self.notebook.add(self.calc_tab, text="Heart Risk Calculator")

        # Build both sections
        self.build_article_tab()
        self.build_calculator_tab()

    def build_article_tab(self):
        container = tk.Frame(self.article_tab, bg="#0d1b2a")
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container, bg="#0d1b2a", highlightthickness=0)
        vsb = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        content = tk.Frame(canvas, bg="#0d1b2a")
        canvas.create_window((0, 0), window=content, anchor="n")


        def _on_mousewheel(e):
            if e.delta:
                canvas.yview_scroll(int(-1*(e.delta/120)), "units")
            else:
                if e.num == 5:
                    canvas.yview_scroll(1, "units")
                elif e.num == 4:
                    canvas.yview_scroll(-1, "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        canvas.bind_all("<Button-4>", _on_mousewheel)
        canvas.bind_all("<Button-5>", _on_mousewheel)
        content.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        tk.Label(content, text=ARTICLE_TEXT, justify="left", wraplength=800,
                 bg="#0d1b2a", fg="#e0e1dd", font=("Arial", 12)).pack(padx=20, pady=20)

    # -------------------- CALCULATOR TAB --------------------
    def build_calculator_tab(self):
        # Main layout: scrollable & centered
        middle = tk.Frame(self.calc_tab, bg="#0d1b2a")
        middle.pack(fill="both", expand=True)

        self.vsb = ttk.Scrollbar(middle, orient="vertical")
        self.vsb.pack(side="right", fill="y")

        self.canvas = tk.Canvas(middle, bg="#0d1b2a", highlightthickness=0,
                                yscrollcommand=self.vsb.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.vsb.config(command=self.canvas.yview)

        self.content_frame = tk.Frame(self.canvas, bg="#0d1b2a")
        self._content_window_id = self.canvas.create_window((0, 0),
                                                            window=self.content_frame,
                                                            anchor="nw", width=INNER_WIDTH)

        self.content_frame.bind("<Configure>", self._on_content_config)
        self.canvas.bind("<Configure>", self._on_canvas_config)
        self.root.bind("<Configure>", self._on_root_config)

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

        # --- Build calculator UI ---
        self._build_calculator_ui(self.content_frame)

        # --- Credits at bottom ---
        self.credits = tk.Label(self.calc_tab,
                                text="Created by Nurjahan, Kantho, Subaita, Humayra",
                                bg="#0d1b2a", fg="#9fb3c8",
                                font=("Arial", 10, "italic"),
                                anchor="center", justify="center")
        self.credits.pack(side="bottom", pady=10, fill="x")

        self.root.update_idletasks()
        self._center_content()

    # --- Event handlers ---
    def _on_content_config(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_config(self, event):
        self._center_content()

    def _on_root_config(self, event):
        self._center_content()

    def _center_content(self):
        canvas_w = self.canvas.winfo_width()
        if canvas_w <= 0:
            return
        if canvas_w >= INNER_WIDTH:
            x = int((canvas_w - INNER_WIDTH) / 2)
            self.canvas.coords(self._content_window_id, x, 0)
            self.canvas.itemconfigure(self._content_window_id, width=INNER_WIDTH)
        else:
            new_w = max(300, canvas_w - 20)
            self.canvas.coords(self._content_window_id, 10, 0)
            self.canvas.itemconfigure(self._content_window_id, width=new_w)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_mousewheel(self, event):
        if hasattr(event, "delta") and event.delta:
            move = int(-1 * (event.delta / 120))
        else:
            if event.num == 4:
                move = -1
            elif event.num == 5:
                move = 1
            else:
                move = 0
        if move == 0:
            return
        top, bottom = self.canvas.yview()
        if move < 0 and top <= 0.0:
            self.canvas.yview_moveto(0.0)
            return
        if move > 0 and bottom >= 1.0:
            self.canvas.yview_moveto(1.0)
            return
        self.canvas.yview_scroll(move * 3, "units")

    # --- Build calculator form ---
    def _build_calculator_ui(self, frame):
        tk.Label(frame, text="❤️ AI Heart Risk Assessment", font=("Arial", 18, "bold"),
                 fg="#f5f3f4", bg="#0d1b2a").pack(pady=10)
        tk.Label(frame, text="Fill in your details below and get a quick risk estimate.",
                 font=("Arial", 11), fg="#adb5bd", bg="#0d1b2a").pack(pady=5)

        info_frame = tk.LabelFrame(frame, text="Basic Information", fg="#f5f3f4",
                                   bg="#0d1b2a", font=("Arial", 12, "bold"))
        info_frame.pack(fill="x", padx=12, pady=8)

        self.entries = {}
        for label in ["Age", "Gender (Male/Female/Other)", "Weight (kg)", "Height (m)"]:
            row = tk.Frame(info_frame, bg="#0d1b2a")
            row.pack(fill='x', padx=8, pady=4)
            tk.Label(row, text=label, bg="#0d1b2a", fg="#e0e1dd",
                     font=("Arial", 10)).pack(side='left')
            e = tk.Entry(row, width=20, font=("Arial", 10))
            e.pack(side='right')
            self.entries[label] = e

        q_frame = tk.LabelFrame(frame, text="Health & Lifestyle", fg="#f5f3f4",
                                bg="#0d1b2a", font=("Arial", 12, "bold"))
        q_frame.pack(fill="x", padx=12, pady=8)

        self.question_vars = []
        yes_no_questions = [
            ("High Blood Pressure?", 4), ("Diabetes?", 4), ("High Cholesterol?", 3),
            ("Family History of Heart Disease?", 3), ("Do you smoke?", 4),
            ("Do you exercise at least 3 times a week?", -2), ("Do you eat oily/junk food?", 2),
            ("Do you feel stressed often?", 2), ("Do you sleep less than 6 hours?", 2),
            ("Do you feel chest pain?", 6), ("Shortness of breath?", 4),
            ("Alcohol > moderate amounts weekly? (Yes/No)", 2),
            ("Prior heart procedure (stent/bypass)?", 4),
            ("Pregnancy-related complications? (if female)", 3)
        ]

        for q, w in yes_no_questions:
            var = tk.StringVar(value="no")
            row = tk.Frame(q_frame, bg="#0d1b2a")
            row.pack(anchor="w", padx=6, pady=3, fill='x')
            tk.Label(row, text=q, bg="#0d1b2a", fg="#e0e1dd",
                     font=("Arial", 10)).pack(side="left")
            tk.Radiobutton(row, text="Yes", variable=var, value="yes", bg="#0d1b2a",
                           fg="#00b4d8", selectcolor="#0d1b2a").pack(side="right", padx=6)
            tk.Radiobutton(row, text="No", variable=var, value="no", bg="#0d1b2a",
                           fg="#00b4d8", selectcolor="#0d1b2a").pack(side="right", padx=6)
            self.question_vars.append((q, var, w))

        stress_row = tk.Frame(q_frame, bg="#0d1b2a")
        stress_row.pack(fill='x', padx=6, pady=3)
        tk.Label(stress_row, text="Stress level (0-10):", bg="#0d1b2a", fg="#e0e1dd").pack(side='left')
        self.stress_var = tk.IntVar(value=3)
        stress_scale = tk.Scale(stress_row, from_=0, to=10, orient='horizontal',
                                variable=self.stress_var, bg="#0d1b2a", fg="#e0e1dd")
        stress_scale.pack(side='right', fill='x', expand=True)

        tk.Button(frame, text="Calculate My Heart Risk ❤️", font=("Arial", 12, "bold"),
                  bg="#00b4d8", fg="white", relief="flat", command=self.calculate_risk).pack(pady=14)

    # --- Risk calculation logic ---
    def calculate_risk(self):
        score = 0
        personal_advice = []
        try:
            age = int(self.entries["Age"].get())
            gender = self.entries["Gender (Male/Female/Other)"].get().strip().lower()
            weight = float(self.entries["Weight (kg)"].get())
            height = float(self.entries["Height (m)"].get())
        except Exception:
            messagebox.showerror("Error", "Please fill Age, Gender, Weight and Height correctly!")
            return

        bmi = round(weight / (height ** 2), 1) if height > 0 else 0
        if bmi >= 30:
            score += 4; personal_advice.append("Reduce body fat through exercise and diet.")
        elif bmi >= 25:
            score += 2; personal_advice.append("Try to maintain a healthy weight.")

        if age >= 75:
            score += 6
        elif age >= 65:
            score += 4
        elif age >= 55:
            score += 2

        for q, var, w in self.question_vars:
            ans = var.get()
            if w < 0:
                if ans == 'no':
                    score += abs(w)
                    personal_advice.append("Increase physical activity — try at least 30 mins most days.")
            else:
                if ans == 'yes':
                    score += w
                    if 'Blood Pressure' in q:
                        personal_advice.append("Monitor BP and reduce salt intake.")
                    elif 'Diabetes' in q:
                        personal_advice.append("Control sugar through diet & medication.")
                    elif 'Cholesterol' in q:
                        personal_advice.append("Avoid fried foods and monitor cholesterol.")
                    elif 'Family History' in q:
                        personal_advice.append("Be cautious with lifestyle due to family history.")
                    elif 'smoke' in q:
                        personal_advice.append("Quit smoking completely.")
                    elif 'oily' in q:
                        personal_advice.append("Cut down on junk food.")
                    elif 'chest pain' in q:
                        personal_advice.append("Seek medical advice immediately.")
                    elif 'Shortness' in q:
                        personal_advice.append("Consult a doctor for breathing issues.")
                    elif 'Alcohol' in q:
                        personal_advice.append("Limit alcohol consumption.")
                    elif 'Prior heart procedure' in q:
                        personal_advice.append("Keep up with regular cardiology follow-ups.")
                    elif 'Pregnancy' in q:
                        personal_advice.append("Discuss pregnancy-related cardiac history with a physician.")

        stress = self.stress_var.get()
        score += int(stress / 3)

        plausible_max = 6 + sum(abs(w) for (_, _, w) in self.question_vars if w > 0) + 4 + 3
        risk_percent = min(round((score / plausible_max) * 100, 1), 99.9)

        if score <= 6:
            risk_level = "Low Risk 🟢"
        elif score <= 14:
            risk_level = "Moderate Risk 🟡"
        else:
            risk_level = "High Risk 🔴"

        result = f"Your BMI: {bmi}\nEstimated Heart Risk: {risk_percent}%\nLevel: {risk_level}\n\n"
        result += "🩺 Personalized Advice:\n" + "\n".join([f"- {tip}" for tip in personal_advice])
        messagebox.showinfo("Heart Risk Report", result)


if __name__ == "__main__":
    root = tk.Tk()
    app = RubiApp(root)
    root.mainloop()

