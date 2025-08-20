from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Output PDF name
pdf_filename = "numpad_keys_reference.pdf"

# Create the document
doc = SimpleDocTemplate(pdf_filename, pagesize=LETTER,
                        rightMargin=40, leftMargin=40,
                        topMargin=40, bottomMargin=40)

# Set up styles
styles = getSampleStyleSheet()
style_title = styles['Title']
style_heading = styles['Heading2']
style_normal = styles['BodyText']

# Document content
content = []

# Title
content.append(Paragraph("Numpad Key Names for Game Binds", style_title))
content.append(Spacer(1, 12))

# Description
desc = ("Use these key names in your game config files (like autoexec.cfg or input.ini) "
        "to bind actions to your numpad. Names vary slightly between engines, but this table "
        "covers the most commonly accepted key identifiers.")
content.append(Paragraph(desc, style_normal))
content.append(Spacer(1, 12))

# Section 1: Standard Keypad Keys
content.append(Paragraph("Standard Keypad (Numpad) Keys", style_heading))

standard_keys_data = [
    ["Key Label", "Common Bind Name(s)"],
    ["Num Lock", "kp_numlock, numlock"],
    ["/ (Divide)", "kp_slash, kp_divide"],
    ["* (Multiply)", "kp_multiply, *"],
    ["- (Minus)", "kp_minus, -"],
    ["+ (Plus)", "kp_plus, +"],
    ["Enter", "kp_enter, enter"],
    [". (Decimal)", "kp_del, kp_period, ."]
]

standard_table = Table(standard_keys_data, hAlign='LEFT')
standard_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('GRID', (0,0), (-1,-1), 0.5, colors.black),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('FONTSIZE', (0,0), (-1,-1), 10),
]))
content.append(standard_table)
content.append(Spacer(1, 12))

# Section 2: Keypad Number Keys
content.append(Paragraph("Keypad Number Keys", style_heading))

number_keys_data = [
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
    ["9", "kp_pgup, kp_9"],
]

number_table = Table(number_keys_data, hAlign='LEFT')
number_table.setStyle(standard_table._argW, standard_table._cellvalues)  # copy same styling
number_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('GRID', (0,0), (-1,-1), 0.5, colors.black),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('FONTSIZE', (0,0), (-1,-1), 10),
]))
content.append(number_table)
content.append(Spacer(1, 12))

# Section 3: Alternative/Legacy Names
content.append(Paragraph("Alternative/Legacy Names (Some Engines/Games)", style_heading))

alt_text = (
    "Depending on the game engine or config tool, you might also encounter alternative names like:<br/>"
    "- <b>kp_dec</b> instead of <b>kp_del</b><br/>"
    "- <b>kp_dot</b> instead of <b>kp_period</b><br/>"
    "- <b>numpad0, numpad1</b>, etc. (common in Unreal/Unity)<br/>"
    "- <b>keypad_0</b>, <b>keypad_1</b>, etc.<br/>"
    "- <b>numpadenter</b> instead of <b>kp_enter</b>"
)
content.append(Paragraph(alt_text, style_normal))
content.append(Spacer(1, 12))

# Section 4: Tip
content.append(Paragraph("Best Practice Tip", style_heading))
tip_text = (
    "If you're unsure what a key is called in your game:<br/>"
    "- Use the in-game console and press the key (some games echo the key name).<br/>"
    "- Check the game's keybinding menu.<br/>"
    "- Use tools like <b>AutoHotKey</b> or websites like <b>Keycode.info</b> to detect key names."
)
content.append(Paragraph(tip_text, style_normal))

# Build the PDF
doc.build(content)

print(f"PDF generated successfully: {pdf_filename}")
