import tkinter as tk

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("BrainByte Calculator")
        self.root.geometry("360x520")
        self.root.configure(bg="#121420")  # Dark luxury body color
        self.root.resizable(False, False)  # Iwas sira sa UI size

        self.equation = ""

        # 1. Display Screen Area
        self.display_frame = tk.Frame(self.root, bg="#1E1E2C", height=120)
        self.display_frame.pack(expand=True, fill="both")

        self.display_label = tk.Label(
            self.display_frame, 
            text="0", 
            anchor="e", 
            font=("Helvetica", 36, "bold"), 
            bg="#1E1E2C", 
            fg="#FFFFFF", 
            padx=24, 
            pady=20
        )
        self.display_label.pack(expand=True, fill="both")

        # 2. Button Frame / Grid Area
        self.button_frame = tk.Frame(self.root, bg="#121420", padx=8, pady=8)
        self.button_frame.pack(expand=True, fill="both")

        # Mas pinadaling layout para sa Grid mapping
        buttons = [
            ['C', '+/-', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]

        for row_idx, row in enumerate(buttons):
            for col_idx, text in enumerate(row):
                # Setup custom colors for layout
                if text in ['/', '*', '-', '+', '=']:
                    bg_color = "#4F46E5"  # Indigo for operators
                    fg_color = "#FFFFFF"
                elif text in ['C', '+/-', '%']:
                    bg_color = "#9CA3AF"  # Light Grey for extra functions
                    fg_color = "#000000"
                else:
                    bg_color = "#2D3748"  # Slate Dark Grey for digits
                    fg_color = "#FFFFFF"

                btn = tk.Button(
                    self.button_frame, 
                    text=text, 
                    font=("Helvetica", 16, "bold"), 
                    bg=bg_color, 
                    fg=fg_color, 
                    borderwidth=0, 
                    relief="flat",
                    activebackground=bg_color,
                    activeforeground=fg_color,
                    command=lambda t=text: self.on_button_press(t)
                )

                # Malinis na grid handling para sa mahabang '0' at mga katabi nito
                if text == '0':
                    btn.grid(row=row_idx, column=0, columnspan=2, sticky="nsew", padx=4, pady=4)
                elif text == '.':
                    btn.grid(row=row_idx, column=2, sticky="nsew", padx=4, pady=4)
                elif text == '=':
                    btn.grid(row=row_idx, column=3, sticky="nsew", padx=4, pady=4)
                else:
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=4, pady=4)

        # I-configure ang Grid weights para maging pantay-pantay ang laki ng buttons
        for i in range(5):
            self.button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            self.button_frame.columnconfigure(i, weight=1)

    # 3. Calculation and Button Actions Logic
    def on_button_press(self, char):
        current_text = self.display_label.cget("text")

        if char == 'C':
            self.equation = ""
            self.display_label.config(text="0")
        
        elif char == '+/-':
            try:
                if self.equation:
                    if self.equation.startswith('-'):
                        self.equation = self.equation[1:]
                    else:
                        self.equation = '-' + self.equation
                    self.display_label.config(text=self.equation)
            except:
                pass

        elif char == '%':
            try:
                if self.equation:
                    result = str(float(eval(self.equation)) / 100)
                    self.display_label.config(text=result)
                    self.equation = result
            except:
                self.display_label.config(text="Error")
                self.equation = ""

        elif char == '=':
            try:
                result = eval(self.equation)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                
                self.display_label.config(text=str(result))
                self.equation = str(result)
            except ZeroDivisionError:
                self.display_label.config(text="Error")
                self.equation = ""
            except:
                self.display_label.config(text="Error")
                self.equation = ""
        else:
            if current_text == "0" and char != '.':
                self.equation = char
            else:
                self.equation += char
                
            self.display_label.config(text=self.equation)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernCalculator(root)
    root.mainloop()