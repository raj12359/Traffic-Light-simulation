import tkinter as tk
from tkinter import ttk

class TrafficLightApp:
    def __init__(self, root):   # ✅ Corrected init
        self.root = root
        self.root.title("Traffic Light Simulation")
        self.root.resizable(True,True)

        # Default durations (seconds)
        self.green_duration = tk.IntVar(value=6)
        self.yellow_duration = tk.IntVar(value=2)
        self.red_duration = tk.IntVar(value=6)

        # Mode & state
        self.mode_auto = tk.BooleanVar(value=True)  
        self.running = False
        self.state = "RED"
        self.time_left = 0
        self._after_id = None 

        self._build_ui()
        self._draw_lights()
        self._set_state(self.state)

    def _build_ui(self):
        main = ttk.Frame(self.root, padding=12)
        main.grid(row=0, column=0)

        self.canvas = tk.Canvas(main, width=140, height=320, bg="#222")
        self.canvas.grid(row=0, column=0, rowspan=6, padx=(0,12))

        ttk.Label(main, text="Green (s):").grid(row=0, column=1, sticky="w")
        ttk.Spinbox(main, from_=1, to=60, textvariable=self.green_duration, width=6).grid(row=0, column=2)

        ttk.Label(main, text="Yellow (s):").grid(row=1, column=1, sticky="w")
        ttk.Spinbox(main, from_=1, to=30, textvariable=self.yellow_duration, width=6).grid(row=1, column=2)

        ttk.Label(main, text="Red (s):").grid(row=2, column=1, sticky="w")
        ttk.Spinbox(main, from_=1, to=60, textvariable=self.red_duration, width=6).grid(row=2, column=2)

        ttk.Checkbutton(main, text="Automatic mode", variable=self.mode_auto).grid(row=3, column=1, columnspan=2, sticky="w")

        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=4, column=1, columnspan=2, pady=(8,0))
        self.start_btn = ttk.Button(btn_frame, text="Start", command=self.start)
        self.start_btn.grid(row=0, column=0, padx=4)
        self.stop_btn = ttk.Button(btn_frame, text="Stop", command=self.stop, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=4)
        self.next_btn = ttk.Button(btn_frame, text="Next (manual)", command=self.manual_next)
        self.next_btn.grid(row=0, column=2, padx=4)

        self.status_label = ttk.Label(main, text="State: RED", font=("Segoe UI", 10, "bold"))
        self.status_label.grid(row=5, column=1, columnspan=2, sticky="w", pady=(8,0))
        self.timer_label = ttk.Label(main, text="Time left: --", font=("Segoe UI", 10))
        self.timer_label.grid(row=6, column=0, columnspan=3, sticky="w", pady=(6,0))

        ttk.Label(main, text="Tip: Use automatic mode for continuous cycling.", foreground="#555").grid(row=7, column=0, columnspan=3, pady=(10,0))

    def _draw_lights(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(10, 10, 130, 310, fill="#111", outline="#444", width=3)
        self.red_id = self.canvas.create_oval(30, 30, 110, 110, fill="#330000", outline="#660000", width=2)
        self.yellow_id = self.canvas.create_oval(30, 120, 110, 200, fill="#333300", outline="#666600", width=2)
        self.green_id = self.canvas.create_oval(30, 210, 110, 290, fill="#003300", outline="#006600", width=2)

    def _set_state(self, state):
        self.state = state
        colors = {
            "RED": ("#ff0000", "#333300", "#003300"),
            "YELLOW": ("#330000", "#ffff00", "#003300"),
            "GREEN": ("#330000", "#333300", "#00ff00"),
        }
        red, yellow, green = colors[state]
        self.canvas.itemconfig(self.red_id, fill=red)
        self.canvas.itemconfig(self.yellow_id, fill=yellow)
        self.canvas.itemconfig(self.green_id, fill=green)

        self.status_label.config(text=f"State: {state}")
        self.time_left = { "GREEN": self.green_duration, "YELLOW": self.yellow_duration, "RED": self.red_duration }[state].get()
        self._update_timer_label()

    def _update_timer_label(self):
        self.timer_label.config(text=f"Time left: {self.time_left} s")

    def start(self):
        if self.running:
            return
        self.running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self._set_state(self.state)
        self._run_loop()

    def stop(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        if self._after_id:
            self.root.after_cancel(self._after_id)
            self._after_id = None
        self.timer_label.config(text="Time left: --")

    def manual_next(self):
        self._set_state(self._next_state(self.state))

    def _next_state(self, current):
        return {"GREEN": "YELLOW", "YELLOW": "RED", "RED": "GREEN"}[current]

    def _run_loop(self):
        if not self.running:
            return

        if not self.mode_auto.get():
            self._after_id = self.root.after(500, self._run_loop)
            return

        if self.time_left > 0:
            self.time_left -= 1
            self._update_timer_label()
            self._after_id = self.root.after(1000, self._run_loop)
        else:
            self._set_state(self._next_state(self.state))
            self._after_id = self.root.after(1000, self._run_loop)

if __name__ == "__main__":   # ✅ Corrected
    root = tk.Tk()
    try:
        style = ttk.Style(root)
        style.theme_use("clam")
    except:
        pass
    app = TrafficLightApp(root)
    root.mainloop()
