import tkinter as tk
from tkinter import scrolledtext
import random

class UniHelpBot:
    def __init__(self, window):
        self.window = window
        self.window.title("🎓 UniHelp – Campus Assistant")
        self.window.geometry("680x620")
        self.window.configure(bg="#2b2d42")  # Dark navy
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header = tk.Frame(self.window, bg="#3a0ca3", height=90)
        header.pack(fill=tk.X)
        
        title = tk.Label(header, text="🎓 UniHelp Navigator", font=("Montserrat", 20, "bold"),
                         bg="#3a0ca3", fg="#f72585")
        title.pack(pady=12)
        
        subtitle = tk.Label(header, text="Your 24/7 campus companion | Academics • Life • Support",
                            font=("Montserrat", 10), bg="#3a0ca3", fg="#b8c0ff")
        subtitle.pack()
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(self.window, width=75, height=14,
                                                      font=("Segoe UI", 10), bg="#edf2f4",
                                                      fg="#2b2d42", wrap=tk.WORD,
                                                      bd=0, relief=tk.FLAT)
        self.chat_display.insert(tk.END, self.get_welcome())
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)
        
        # Button frame (4x2 grid = 8 options)
        btn_frame = tk.Frame(self.window, bg="#2b2d42")
        btn_frame.pack(pady=10)
        
        btn_style = {
            "font": ("Segoe UI", 10, "bold"),
            "width": 24,
            "pady": 6,
            "bd": 0,
            "cursor": "hand2"
        }
        
        # Row 0
        self.btn1 = tk.Button(btn_frame, text="📚 1. Course Registration", bg="#4cc9f0", fg="#1a1a2e",
                              command=lambda: self.process(1), **btn_style)
        self.btn1.grid(row=0, column=0, padx=5, pady=5)
        
        self.btn2 = tk.Button(btn_frame, text="📖 2. Library Services", bg="#4cc9f0", fg="#1a1a2e",
                              command=lambda: self.process(2), **btn_style)
        self.btn2.grid(row=0, column=1, padx=5, pady=5)
        
        # Row 1
        self.btn3 = tk.Button(btn_frame, text="🏠 3. Housing & Dining", bg="#7209b7", fg="white",
                              command=lambda: self.process(3), **btn_style)
        self.btn3.grid(row=1, column=0, padx=5, pady=5)
        
        self.btn4 = tk.Button(btn_frame, text="🏥 4. Health & Wellness", bg="#7209b7", fg="white",
                              command=lambda: self.process(4), **btn_style)
        self.btn4.grid(row=1, column=1, padx=5, pady=5)
        
        # Row 2
        self.btn5 = tk.Button(btn_frame, text="🚌 5. Campus Shuttle", bg="#f8961e", fg="white",
                              command=lambda: self.process(5), **btn_style)
        self.btn5.grid(row=2, column=0, padx=5, pady=5)
        
        self.btn6 = tk.Button(btn_frame, text="💻 6. IT Support", bg="#f8961e", fg="white",
                              command=lambda: self.process(6), **btn_style)
        self.btn6.grid(row=2, column=1, padx=5, pady=5)
        
        # Row 3
        self.btn7 = tk.Button(btn_frame, text="🎉 7. Upcoming Events", bg="#f72585", fg="white",
                              command=lambda: self.process(7), **btn_style)
        self.btn7.grid(row=3, column=0, padx=5, pady=5)
        
        self.btn8 = tk.Button(btn_frame, text="🎓 8. Graduation Check", bg="#f72585", fg="white",
                              command=lambda: self.process(8), **btn_style)
        self.btn8.grid(row=3, column=1, padx=5, pady=5)
        
        # Bottom controls
        ctrl_frame = tk.Frame(self.window, bg="#2b2d42")
        ctrl_frame.pack(pady=8)
        
        self.clear_btn = tk.Button(ctrl_frame, text="🧹 Clear Chat", bg="#6c757d", fg="white",
                                   font=("Segoe UI", 10), width=12, command=self.clear_chat)
        self.clear_btn.grid(row=0, column=0, padx=10)
        
        self.exit_btn = tk.Button(ctrl_frame, text="🚪 Exit", bg="#d00000", fg="white",
                                  font=("Segoe UI", 10), width=12, command=self.exit_app)
        self.exit_btn.grid(row=0, column=1, padx=10)
        
        # Status bar
        self.status = tk.Label(self.window, text="✅ Ready | Ask anything about campus life",
                               bg="#2b2d42", fg="#adb5bd", font=("Segoe UI", 9))
        self.status.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
    
    def get_welcome(self):
        return (
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "🎓 WELCOME TO UNIHELP – YOUR CAMPUS NAVIGATOR\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Hello! I'm here to help you navigate university life.\n"
            "Select any topic below:\n"
            "  📚 Course registration deadlines & add/drop\n"
            "  📖 Library hours, book renewal, study rooms\n"
            "  🏠 On-campus housing & meal plans\n"
            "  🏥 Health center, counseling, insurance\n"
            "  🚌 Shuttle routes and schedules\n"
            "  💻 WiFi, password reset, software access\n"
            "  🎉 This week's events & clubs\n"
            "  🎓 Degree audit and graduation checklist\n\n"
            "👉 Click any button to get instant answers!\n"
        )
    
    def update_status(self, msg):
        self.status.config(text=msg)
        self.window.update()
    
    def clear_chat(self):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete('1.0', tk.END)
        self.chat_display.insert(tk.END, self.get_welcome())
        self.chat_display.config(state=tk.DISABLED)
        self.update_status("Chat cleared. Ready to help.")
    
    def append_output(self, text):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, "\n" + text + "\n")
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def process(self, choice):
        self.update_status("🔍 Fetching campus info...")
        self.window.after(200, lambda: self._show(choice))
    
    def _show(self, choice):
        if choice == 1:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "📚 COURSE REGISTRATION – FALL 2025\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🗓️ Key dates:\n"
                "   • Registration opens: April 15 (priority by credits)\n"
                "   • Add/Drop period: Aug 25 – Sep 8\n"
                "   • Late registration fee after Sep 8: $50\n"
                "📌 Steps: Log into student portal → Course planning → Add classes → Confirm.\n"
                "💡 Meet advisor before registering if you're undeclared or on probation.\n"
                "⚠️ Waitlist tip: Rank yourself – if you're #1-3, likely to get in within 1 week.\n"
            )
            self.append_output(out)
            self.update_status("Registration info ready.")
        elif choice == 2:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "📖 LIBRARY SERVICES (Main Library)\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "⏰ Hours: Mon–Thu 8am–11pm, Fri 8am–6pm, Sat 10am–6pm, Sun 12pm–10pm.\n"
                "📚 Book renewal: Online via library portal (max 3 renewals).\n"
                "🔇 Study rooms: Book 2-hour slots on 3rd floor (group study) and 4th floor (silent).\n"
                "💻 Tech lending: Laptops, chargers, calculators, headphones (at front desk).\n"
                "📑 Research help: Librarians available 9am–5pm or chat 'Ask a Librarian'.\n"
            )
            self.append_output(out)
            self.update_status("Library services shown.")
        elif choice == 3:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🏠 HOUSING & DINING\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🏘️ Residence halls: North Hall (freshmen), South Hall (upperclass), West Apartments (grad).\n"
                "🍽️ Meal plans: 10-meal ($1200/sem), 14-meal ($1600), unlimited ($2000).\n"
                "🕒 Dining hours: Main cafeteria 7am–8pm, late-night grill 8pm–12am.\n"
                "🛠️ Maintenance requests: Submit via housing portal (response within 48h).\n"
                "🚨 RA on duty: Call front desk after hours for emergencies.\n"
            )
            self.append_output(out)
            self.update_status("Housing info ready.")
        elif choice == 4:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🏥 HEALTH & WELLNESS CENTER\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "📍 Location: Student Union Building, 2nd floor.\n"
                "🩺 Services: Primary care, immunizations, STI testing, nutrition counseling.\n"
                "🧠 Counseling: Free 8 sessions per year – call (555) 123-4567 to schedule.\n"
                "💊 Pharmacy: On-site, accepts most insurance. Generic meds available.\n"
                "🚨 After-hours emergency: Campus Safety at (555) 911-1234 or dial 911.\n"
                "📌 Wellness workshops: Every Wednesday 3pm (anxiety, sleep, finances).\n"
            )
            self.append_output(out)
            self.update_status("Health services info.")
        elif choice == 5:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🚌 CAMPUS SHUTTLE SERVICE\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🟢 Route A (East Loop): Dorms → Library → Science Hall → Union → Stadium\n"
                "🔵 Route B (West Loop): Apartments → Business School → Arts Center → Gym → Union\n"
                "⏰ Schedule: Every 15 minutes, Mon–Fri 7am–10pm, Sat 9am–6pm (no Sunday).\n"
                "📱 Live tracking: Download 'UniRide' app or scan QR at any stop.\n"
                "🎫 Free with student ID. Late-night service (10pm–2am) by request – call 555-RIDE.\n"
            )
            self.append_output(out)
            self.update_status("Shuttle schedule shown.")
        elif choice == 6:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "💻 IT SUPPORT & TECH HELP\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "📶 WiFi: 'UniNet' – use your student ID + password.\n"
                "🔄 Password reset: go to password.uni.edu or visit IT desk (Library 1st floor).\n"
                "💾 Free software: Microsoft Office 365, Adobe Creative Cloud, MATLAB, SPSS.\n"
                "🔧 Computer lab: 24/7 access in Library basement (print 10 pages free/day).\n"
                "📞 Help desk: (555) 678-9101 or chat at help.uni.edu (24/7).\n"
            )
            self.append_output(out)
            self.update_status("IT support info ready.")
        elif choice == 7:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🎉 UPCOMING EVENTS (This Week)\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "📅 Monday, 3pm: Career Fair Prep Workshop – Union Room 204\n"
                "📅 Tuesday, 7pm: International Food Festival – Main Quad (free samples!)\n"
                "📅 Wednesday, 5pm: Guest Lecture 'AI in Healthcare' – Science Hall Auditorium\n"
                "📅 Thursday, 8pm: Comedy Night – Student Lounge (tickets $5)\n"
                "📅 Friday, 2pm: Club Rush – Meet 50+ student clubs – Gymnasium\n"
                "📅 Saturday, 10am: Campus Cleanup Day – Meet at Fountain (free t-shirt)\n"
                "📌 All events are free unless noted. Check 'UniLife' app for details.\n"
            )
            self.append_output(out)
            self.update_status("Events calendar displayed.")
        elif choice == 8:
            out = (
                "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "🎓 GRADUATION CHECKLIST – CLASS OF 2026\n"
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                "✅ Verify degree audit (120 credits minimum, major GPA ≥2.0).\n"
                "✅ Apply for graduation by March 1 (portal → 'Graduation Application').\n"
                "✅ Complete exit survey (sent to your email).\n"
                "✅ Settle all library fines and parking tickets.\n"
                "✅ Order cap & gown by April 15 (bookstore or online).\n"
                "📅 Commencement: May 16, 2026 at 10am – Football Stadium.\n"
                "🎫 Guest tickets: 4 free, extra $10 each (limit 6).\n"
            )
            self.append_output(out)
            self.update_status("Graduation info ready.")
        
        if choice != 7:
            self.append_output("\n💡 Need more? Click another button or check events for this week!\n")
    
    def exit_app(self):
        bye = (
            "\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "👋 Thanks for using UniHelp! Have a great semester.\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        )
        self.append_output(bye)
        self.update_status("Bot terminated. Close window or restart.")
        for btn in [self.btn1, self.btn2, self.btn3, self.btn4, self.btn5, self.btn6, self.btn7, self.btn8, self.clear_btn]:
            btn.config(state=tk.DISABLED)
        self.exit_btn.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = UniHelpBot(root)
    root.mainloop()