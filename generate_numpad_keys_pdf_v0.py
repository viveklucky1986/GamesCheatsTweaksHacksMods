from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", 'B', 14)
        self.cell(0, 10, "Numpad Key Names for Game Binds", ln=True, align='C')
        self.ln(5)

    def section_title(self, title):
        self.set_font("Helvetica", 'B', 12)
        self.set_text_color(30, 30, 30)
        self.cell(0, 10, title, ln=True)
        self.set_text_color(0, 0, 0)

    def add_table(self, data, col_widths=None):
        if not col_widths:
            col_widths = [60, 120]

        self.set_font("Helvetica", 'B', 10)
        for i, header in enumerate(data[0]):
            self.cell(col_widths[i], 8, header, border=1, align='L')
        self.ln()

        self.set_font("Helvetica", '', 10)
        for row in data[1:]:
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 8, cell, border=1)
            self.ln()
        self.ln(3)

    def add_paragraph(self, text):
        self.set_font("Helvetica", '', 10)
        self.multi_cell(0, 6, text)
        self.ln(2)


pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Description
pdf.add_paragraph("Use these key names in your game config files (like autoexec.cfg or input.ini) "
                  "to bind actions to your numpad. Names vary slightly between engines, but this table "
                  "covers the most commonly accepted key identifiers.")

# Section 1
pdf.section_title("Standard Keypad (Numpad) Keys")
standard_keys = [
    ["Key Label", "Common Bind Name(s)"],
    ["Num Lock", "kp_numlock, numlock"],
    ["/ (Divide)", "kp_slash, kp_divide"],
    ["* (Multiply)", "kp_multiply, *"],
    ["- (Minus)", "kp_minus, -"],
    ["+ (Plus)", "kp_plus, +"],
    ["Enter", "kp_enter, enter"],
    [". (Decimal)", "kp_del, kp_period, ."]
]
pdf.add_table(standard_keys)

# Section 2
pdf.section_title("Keypad Number Keys")
number_keys = [
    ["Key Label", "Common Bind Name(s)"],
    ["0", "kp_ins, kp_0"],
    ["1", "kp_end, kp_1"],
    ["2", "kp_downarrow, kp_2"],
    ["3", "kp_pgdn, kp_3"],
    ["4", "kp_leftarrow, kp_4"],
    ["5", "kp_5"],
    ["6", "kp_rightarrow, kp_6"],
    ["7", "kp_home, kp_7"],
    ["8", "kp_uparrow, kp_8"],
    ["9", "kp_pgup, kp_9"]
]
pdf.add_table(number_keys)

# Section 3
pdf.section_title("Alternative/Legacy Names (Some Engines/Games)")
pdf.add_paragraph(
    "Depending on the game engine or config tool, you might also encounter alternative names like:\n"
    "- kp_dec instead of kp_del\n"
    "- kp_dot instead of kp_period\n"
    "- numpad0, numpad1, etc. (common in Unreal/Unity)\n"
    "- keypad_0, keypad_1, etc.\n"
    "- numpadenter instead of kp_enter"
)

# Section 4
pdf.section_title("Best Practice Tip")
pdf.add_paragraph(
    "If you're unsure what a key is called in your game:\n"
    "- Use the in-game console and press the key (some games echo the key name).\n"
    "- Check the game's keybinding menu.\n"
    "- Use tools like AutoHotKey or websites like Keycode.info to detect key names."
)

# Save the PDF
pdf.output("numpad_keys_reference.pdf")
print("PDF created: numpad_keys_reference.pdf")
