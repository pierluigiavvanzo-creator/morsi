"""
Generate Educational PDFs for "Missioni nello Spazio / Space Missions" Kit
For children aged 4-8 years old
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import cm, mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# Colors
ORANGE = HexColor("#F97316")
AMBER = HexColor("#F59E0B")
CYAN = HexColor("#06B6D4")
TEAL = HexColor("#14B8A6")
YELLOW = HexColor("#EAB308")
SLATE = HexColor("#334155")
LIGHT_GRAY = HexColor("#F1F5F9")
LIGHT_ORANGE = HexColor("#FFF7ED")
LIGHT_CYAN = HexColor("#ECFEFF")
LIGHT_YELLOW = HexColor("#FEFCE8")

OUTPUT_DIR = "/app/backend/static/pdfs"

def draw_header(c, title, subtitle, mission_num, color):
    """Draw a colorful header for each worksheet"""
    width, height = A4
    
    # Header background
    c.setFillColor(color)
    c.rect(0, height - 3*cm, width, 3*cm, fill=1, stroke=0)
    
    # Title
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1.5*cm, height - 2*cm, title)
    
    # Subtitle
    c.setFont("Helvetica", 12)
    c.drawString(1.5*cm, height - 2.6*cm, subtitle)
    
    # Mission badge
    c.setFillColor(white)
    c.circle(width - 2*cm, height - 1.5*cm, 1*cm, fill=1, stroke=0)
    c.setFillColor(color)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width - 2*cm, height - 1.7*cm, f"M{mission_num}")

def draw_footer(c, page_text):
    """Draw footer with page info"""
    width, height = A4
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 9)
    c.drawString(1.5*cm, 1*cm, "Missioni nello Spazio © 2025")
    c.drawRightString(width - 1.5*cm, 1*cm, page_text)

def draw_star(c, x, y, size, color):
    """Draw a simple star shape"""
    c.setFillColor(color)
    c.setStrokeColor(color)
    from reportlab.lib.colors import Color
    # Simple star using lines
    points = []
    import math
    for i in range(5):
        angle = math.pi/2 + i * 4 * math.pi / 5
        points.append((x + size * math.cos(angle), y + size * math.sin(angle)))
        angle = math.pi/2 + (i + 0.5) * 4 * math.pi / 5
        points.append((x + size/2 * math.cos(angle), y + size/2 * math.sin(angle)))
    
    path = c.beginPath()
    path.moveTo(points[0][0], points[0][1])
    for point in points[1:]:
        path.lineTo(point[0], point[1])
    path.close()
    c.drawPath(path, fill=1, stroke=0)

def draw_planet(c, x, y, radius, color, ring=False):
    """Draw a planet circle"""
    c.setFillColor(color)
    c.circle(x, y, radius, fill=1, stroke=0)
    if ring:
        c.setStrokeColor(HexColor("#94A3B8"))
        c.setLineWidth(2)
        c.ellipse(x - radius*1.5, y - radius*0.3, x + radius*1.5, y + radius*0.3, fill=0, stroke=1)

def draw_checkbox(c, x, y, size=0.5*cm):
    """Draw an empty checkbox"""
    c.setStrokeColor(SLATE)
    c.setLineWidth(1)
    c.rect(x, y, size, size, fill=0, stroke=1)

# ============================================
# PDF 1: Solar System Map to Color
# ============================================
def create_pdf_01_solar_system():
    filename = os.path.join(OUTPUT_DIR, "01_mappa_sistema_solare.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Mappa del Sistema Solare", "Colora i pianeti e scrivi i loro nomi!", 1, ORANGE)
    draw_footer(c, "Scheda 1 di 10")
    
    # Instructions
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1.5*cm, height - 4.5*cm, "Colora ogni pianeta e scrivi il suo nome sulla linea:")
    
    # Sun
    c.setFillColor(YELLOW)
    c.circle(2.5*cm, height - 10*cm, 1.5*cm, fill=1, stroke=0)
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(2.5*cm, height - 12*cm, "SOLE")
    
    # Planets (circles to color - shown as outlines)
    planets = [
        ("Mercurio", 4.5*cm, 0.3*cm, HexColor("#9CA3AF")),
        ("Venere", 5.8*cm, 0.5*cm, HexColor("#FDE68A")),
        ("Terra", 7.2*cm, 0.5*cm, HexColor("#60A5FA")),
        ("Marte", 8.8*cm, 0.4*cm, HexColor("#F87171")),
        ("Giove", 11*cm, 1*cm, HexColor("#FB923C")),
        ("Saturno", 14*cm, 0.9*cm, HexColor("#FCD34D")),
        ("Urano", 16.5*cm, 0.6*cm, HexColor("#67E8F9")),
        ("Nettuno", 18.5*cm, 0.6*cm, HexColor("#3B82F6")),
    ]
    
    y_pos = height - 10*cm
    for name, x_offset, radius, color in planets:
        # Planet outline (to color)
        c.setStrokeColor(SLATE)
        c.setLineWidth(2)
        c.setFillColor(white)
        c.circle(x_offset, y_pos, radius*cm, fill=1, stroke=1)
        
        # Line for name
        c.setStrokeColor(LIGHT_GRAY)
        c.setLineWidth(1)
        c.line(x_offset - 1*cm, y_pos - 2*cm, x_offset + 1*cm, y_pos - 2*cm)
        
        # Small hint (first letter)
        c.setFillColor(HexColor("#CBD5E1"))
        c.setFont("Helvetica", 8)
        c.drawCentredString(x_offset, y_pos - 2.5*cm, f"({name[0]}...)")
    
    # Color guide at bottom
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 16*cm, "Guida ai colori:")
    
    y = height - 17*cm
    for i, (name, _, _, color) in enumerate(planets):
        col = i % 4
        row = i // 4
        x = 1.5*cm + col * 5*cm
        y_item = y - row * 1.2*cm
        
        c.setFillColor(color)
        c.circle(x + 0.3*cm, y_item + 0.2*cm, 0.3*cm, fill=1, stroke=0)
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 10)
        c.drawString(x + 0.8*cm, y_item, name)
    
    # Fun fact box
    c.setFillColor(LIGHT_CYAN)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 2.5*cm, 10, fill=1, stroke=0)
    c.setFillColor(CYAN)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2*cm, 3.7*cm, "Lo sapevi?")
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 10)
    c.drawString(2*cm, 3*cm, "Giove è così grande che potrebbe contenere 1.300 Terre!")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 2: Planet Quiz with Stickers
# ============================================
def create_pdf_02_planet_quiz():
    filename = os.path.join(OUTPUT_DIR, "02_quiz_pianeti.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Quiz sui Pianeti", "Rispondi alle domande e guadagna stelle!", 1, ORANGE)
    draw_footer(c, "Scheda 2 di 10")
    
    questions = [
        ("1. Qual è il pianeta più vicino al Sole?", ["Venere", "Mercurio", "Terra"], 1),
        ("2. Quale pianeta è chiamato 'pianeta rosso'?", ["Giove", "Saturno", "Marte"], 2),
        ("3. Quale pianeta ha gli anelli più famosi?", ["Saturno", "Urano", "Nettuno"], 0),
        ("4. Su quale pianeta viviamo noi?", ["Marte", "Venere", "Terra"], 2),
        ("5. Qual è il pianeta più grande?", ["Saturno", "Giove", "Urano"], 1),
    ]
    
    y = height - 5*cm
    for question, options, correct in questions:
        c.setFillColor(SLATE)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(1.5*cm, y, question)
        
        y -= 0.8*cm
        for i, option in enumerate(options):
            draw_checkbox(c, 2*cm, y - 0.1*cm)
            c.setFont("Helvetica", 11)
            c.drawString(2.8*cm, y, option)
            y -= 0.7*cm
        
        # Star for correct answer
        c.setStrokeColor(AMBER)
        c.setLineWidth(1)
        c.circle(width - 2.5*cm, y + 1.5*cm, 0.5*cm, fill=0, stroke=1)
        
        y -= 0.8*cm
    
    # Sticker area
    c.setFillColor(LIGHT_YELLOW)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 4*cm, 10, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2*cm, 5.2*cm, "Area Stelle Premio:")
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 10)
    c.drawString(2*cm, 4.5*cm, "Incolla una stella per ogni risposta corretta!")
    
    # Empty star outlines
    for i in range(5):
        c.setStrokeColor(AMBER)
        c.setLineWidth(2)
        x = 3*cm + i * 3*cm
        c.circle(x, 3*cm, 0.8*cm, fill=0, stroke=1)
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 3: Build Your Paper Rocket
# ============================================
def create_pdf_03_paper_rocket():
    filename = os.path.join(OUTPUT_DIR, "03_razzo_di_carta.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Costruisci il Tuo Razzo", "Ritaglia, piega e incolla!", 1, ORANGE)
    draw_footer(c, "Scheda 3 di 10")
    
    # Instructions
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1.5*cm, height - 4.5*cm, "Istruzioni:")
    
    instructions = [
        "1. Ritaglia tutte le parti lungo le linee tratteggiate",
        "2. Piega lungo le linee continue",
        "3. Incolla le linguette dove indicato",
        "4. Decora il tuo razzo con i colori!"
    ]
    
    y = height - 5.5*cm
    c.setFont("Helvetica", 11)
    for inst in instructions:
        c.drawString(2*cm, y, inst)
        y -= 0.7*cm
    
    # Rocket body template (simplified rectangle with pointed top)
    c.setStrokeColor(SLATE)
    c.setLineWidth(1)
    c.setDash([3, 3])  # Dashed line for cutting
    
    # Main body
    body_x = width/2 - 3*cm
    body_y = height - 18*cm
    body_width = 6*cm
    body_height = 8*cm
    
    c.rect(body_x, body_y, body_width, body_height, fill=0, stroke=1)
    
    # Nose cone (triangle)
    c.line(body_x, body_y + body_height, body_x + body_width/2, body_y + body_height + 3*cm)
    c.line(body_x + body_width, body_y + body_height, body_x + body_width/2, body_y + body_height + 3*cm)
    
    # Fins
    c.line(body_x, body_y, body_x - 1.5*cm, body_y - 2*cm)
    c.line(body_x - 1.5*cm, body_y - 2*cm, body_x, body_y - 2*cm)
    c.line(body_x, body_y - 2*cm, body_x, body_y)
    
    c.line(body_x + body_width, body_y, body_x + body_width + 1.5*cm, body_y - 2*cm)
    c.line(body_x + body_width + 1.5*cm, body_y - 2*cm, body_x + body_width, body_y - 2*cm)
    c.line(body_x + body_width, body_y - 2*cm, body_x + body_width, body_y)
    
    c.setDash([])  # Reset to solid
    
    # Labels
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 9)
    c.drawCentredString(width/2, body_y + body_height/2, "CORPO DEL RAZZO")
    c.drawCentredString(width/2, body_y + body_height + 1.5*cm, "PUNTA")
    c.drawString(body_x - 2*cm, body_y - 1*cm, "ALETTA")
    c.drawString(body_x + body_width + 0.5*cm, body_y - 1*cm, "ALETTA")
    
    # Window circle
    c.setStrokeColor(CYAN)
    c.setLineWidth(2)
    c.circle(width/2, body_y + body_height - 2*cm, 1*cm, fill=0, stroke=1)
    c.setFont("Helvetica", 8)
    c.setFillColor(CYAN)
    c.drawCentredString(width/2, body_y + body_height - 2*cm - 0.3*cm, "oblò")
    
    # Decoration area
    c.setFillColor(LIGHT_ORANGE)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 3*cm, 10, fill=1, stroke=0)
    c.setFillColor(ORANGE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2*cm, 4.2*cm, "Dai un nome al tuo razzo:")
    c.setStrokeColor(SLATE)
    c.setLineWidth(1)
    c.line(7*cm, 4.2*cm, width - 2*cm, 4.2*cm)
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 4: Design Your Space Suit
# ============================================
def create_pdf_04_space_suit():
    filename = os.path.join(OUTPUT_DIR, "04_tuta_spaziale.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Disegna la Tua Tuta Spaziale", "Progetta la tuta perfetta per lo spazio!", 2, CYAN)
    draw_footer(c, "Scheda 4 di 10")
    
    # Instructions
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 4.5*cm, "Disegna e colora la tua tuta spaziale. Non dimenticare:")
    
    items = ["Casco con visiera", "Guanti speciali", "Stivali magnetici", "Zaino con ossigeno", "Il tuo nome!"]
    y = height - 5.5*cm
    c.setFont("Helvetica", 11)
    for item in items:
        draw_checkbox(c, 2*cm, y - 0.1*cm)
        c.drawString(2.8*cm, y, item)
        y -= 0.7*cm
    
    # Drawing area (large rectangle)
    c.setStrokeColor(LIGHT_GRAY)
    c.setLineWidth(2)
    c.setFillColor(white)
    c.roundRect(1.5*cm, 3*cm, width - 3*cm, height - 12*cm, 15, fill=1, stroke=1)
    
    # Simple astronaut outline to trace/fill
    center_x = width/2
    center_y = height/2 - 1*cm
    
    # Helmet outline
    c.setStrokeColor(HexColor("#E2E8F0"))
    c.setLineWidth(3)
    c.circle(center_x, center_y + 4*cm, 2*cm, fill=0, stroke=1)
    
    # Body outline
    c.roundRect(center_x - 2.5*cm, center_y - 3*cm, 5*cm, 6*cm, 20, fill=0, stroke=1)
    
    # Arms
    c.line(center_x - 2.5*cm, center_y + 2*cm, center_x - 4.5*cm, center_y)
    c.line(center_x + 2.5*cm, center_y + 2*cm, center_x + 4.5*cm, center_y)
    
    # Legs
    c.line(center_x - 1*cm, center_y - 3*cm, center_x - 1.5*cm, center_y - 6*cm)
    c.line(center_x + 1*cm, center_y - 3*cm, center_x + 1.5*cm, center_y - 6*cm)
    
    # Label
    c.setFillColor(HexColor("#CBD5E1"))
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(center_x, center_y - 7*cm, "Completa e colora l'astronauta!")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 5: Space Menu - What Astronauts Eat
# ============================================
def create_pdf_05_space_menu():
    filename = os.path.join(OUTPUT_DIR, "05_menu_spaziale.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Menu Spaziale", "Cosa mangiano gli astronauti?", 2, CYAN)
    draw_footer(c, "Scheda 5 di 10")
    
    # Info section
    c.setFillColor(LIGHT_CYAN)
    c.roundRect(1.5*cm, height - 8*cm, width - 3*cm, 3*cm, 10, fill=1, stroke=0)
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2*cm, height - 5.5*cm, "Gli astronauti mangiano cibi speciali!")
    c.setFont("Helvetica", 10)
    c.drawString(2*cm, height - 6.3*cm, "Il cibo deve essere leggero, nutriente e facile da mangiare")
    c.drawString(2*cm, height - 7*cm, "senza gravità. Spesso è liofilizzato o in tubetti!")
    
    # Menu creation activity
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1.5*cm, height - 9.5*cm, "Crea il tuo menu spaziale per un giorno:")
    
    meals = [
        ("COLAZIONE", "🌅"),
        ("PRANZO", "☀️"),
        ("CENA", "🌙"),
        ("SNACK", "⭐"),
    ]
    
    y = height - 11*cm
    for meal, emoji in meals:
        c.setFillColor(AMBER)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(2*cm, y, meal)
        
        # Lines for writing
        c.setStrokeColor(LIGHT_GRAY)
        c.setLineWidth(1)
        c.line(5*cm, y, width - 2*cm, y)
        c.line(5*cm, y - 0.8*cm, width - 2*cm, y - 0.8*cm)
        
        y -= 2.5*cm
    
    # Fun facts
    c.setFillColor(LIGHT_YELLOW)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 4*cm, 10, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2*cm, 5.2*cm, "Curiosità spaziali:")
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 10)
    c.drawString(2*cm, 4.4*cm, "• Il pane è vietato: le briciole volano ovunque!")
    c.drawString(2*cm, 3.6*cm, "• La pizza può essere ordinata... dalla Terra!")
    c.drawString(2*cm, 2.8*cm, "• L'acqua viene riciclata al 90%!")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 6: Space Station Maze
# ============================================
def create_pdf_06_maze():
    filename = os.path.join(OUTPUT_DIR, "06_labirinto_spaziale.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Labirinto della Stazione Spaziale", "Aiuta l'astronauta a trovare la navetta!", 2, CYAN)
    draw_footer(c, "Scheda 6 di 10")
    
    # Instructions
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 4.5*cm, "Traccia il percorso dall'astronauta alla navetta spaziale:")
    
    # Maze area
    maze_x = 2*cm
    maze_y = 4*cm
    maze_width = width - 4*cm
    maze_height = height - 10*cm
    
    c.setStrokeColor(SLATE)
    c.setLineWidth(2)
    c.rect(maze_x, maze_y, maze_width, maze_height, fill=0, stroke=1)
    
    # Draw maze walls (simplified grid-based maze)
    c.setLineWidth(3)
    c.setStrokeColor(HexColor("#475569"))
    
    # Horizontal walls
    walls_h = [
        (4*cm, 18*cm, 8*cm, 18*cm),
        (10*cm, 18*cm, 14*cm, 18*cm),
        (3*cm, 15*cm, 7*cm, 15*cm),
        (9*cm, 15*cm, 13*cm, 15*cm),
        (15*cm, 15*cm, 18*cm, 15*cm),
        (5*cm, 12*cm, 11*cm, 12*cm),
        (13*cm, 12*cm, 17*cm, 12*cm),
        (3*cm, 9*cm, 6*cm, 9*cm),
        (8*cm, 9*cm, 12*cm, 9*cm),
        (14*cm, 9*cm, 18*cm, 9*cm),
        (4*cm, 6*cm, 10*cm, 6*cm),
        (12*cm, 6*cm, 16*cm, 6*cm),
    ]
    
    # Vertical walls
    walls_v = [
        (6*cm, 16*cm, 6*cm, 19*cm),
        (12*cm, 16*cm, 12*cm, 20*cm),
        (16*cm, 13*cm, 16*cm, 17*cm),
        (4*cm, 10*cm, 4*cm, 14*cm),
        (10*cm, 10*cm, 10*cm, 14*cm),
        (8*cm, 7*cm, 8*cm, 11*cm),
        (14*cm, 5*cm, 14*cm, 9*cm),
        (18*cm, 7*cm, 18*cm, 12*cm),
    ]
    
    for x1, y1, x2, y2 in walls_h + walls_v:
        c.line(x1, y1, x2, y2)
    
    # Start point (astronaut)
    c.setFillColor(ORANGE)
    c.circle(3*cm, height - 6*cm, 0.5*cm, fill=1, stroke=0)
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(3*cm, height - 5*cm, "INIZIO")
    
    # End point (shuttle)
    c.setFillColor(CYAN)
    c.circle(width - 3*cm, 5*cm, 0.5*cm, fill=1, stroke=0)
    c.setFillColor(SLATE)
    c.drawCentredString(width - 3*cm, 6*cm, "ARRIVO")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 7: Moon Phases to Cut Out
# ============================================
def create_pdf_07_moon_phases():
    filename = os.path.join(OUTPUT_DIR, "07_fasi_lunari.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Le Fasi della Luna", "Ritaglia e metti in ordine le fasi lunari!", 3, AMBER)
    draw_footer(c, "Scheda 7 di 10")
    
    # Instructions
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 4.5*cm, "Ritaglia i cerchi e incollali nell'ordine corretto:")
    
    # Moon phases
    phases = [
        ("Luna Nuova", 0),      # All dark
        ("Primo Quarto", 0.5),  # Half right lit
        ("Luna Piena", 1),      # All lit
        ("Ultimo Quarto", 0.5), # Half left lit
    ]
    
    # Phase circles to cut out
    y = height - 8*cm
    x_start = 2.5*cm
    spacing = 4.5*cm
    
    for i, (name, lit) in enumerate(phases):
        x = x_start + i * spacing
        
        # Dashed circle for cutting
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.setDash([3, 3])
        c.circle(x, y, 1.5*cm, fill=0, stroke=1)
        c.setDash([])
        
        # Moon appearance
        c.setFillColor(HexColor("#1E293B"))  # Dark part
        c.circle(x, y, 1.3*cm, fill=1, stroke=0)
        
        if lit == 1:  # Full moon
            c.setFillColor(HexColor("#FEF3C7"))
            c.circle(x, y, 1.3*cm, fill=1, stroke=0)
        elif lit == 0.5 and i == 1:  # First quarter (right half lit)
            c.setFillColor(HexColor("#FEF3C7"))
            # Right semicircle
            path = c.beginPath()
            path.arc(x - 1.3*cm, y - 1.3*cm, x + 1.3*cm, y + 1.3*cm, -90, 180)
            c.drawPath(path, fill=1, stroke=0)
        elif lit == 0.5 and i == 3:  # Last quarter (left half lit)
            c.setFillColor(HexColor("#FEF3C7"))
            # Left semicircle
            path = c.beginPath()
            path.arc(x - 1.3*cm, y - 1.3*cm, x + 1.3*cm, y + 1.3*cm, 90, 180)
            c.drawPath(path, fill=1, stroke=0)
        
        # Name below
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 9)
        c.drawCentredString(x, y - 2.2*cm, name)
    
    # Empty boxes to paste phases in order
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 14*cm, "Incolla qui le fasi nell'ordine corretto (1-4):")
    
    y_boxes = height - 18*cm
    for i in range(4):
        x = x_start + i * spacing
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.circle(x, y_boxes, 1.5*cm, fill=0, stroke=1)
        
        # Number
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(x, y_boxes - 2.3*cm, str(i + 1))
    
    # Fun fact
    c.setFillColor(LIGHT_YELLOW)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 3*cm, 10, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(2*cm, 4.2*cm, "Lo sapevi?")
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 10)
    c.drawString(2*cm, 3.4*cm, "La Luna impiega circa 29 giorni per completare tutte le sue fasi!")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 8: Mission Logbook
# ============================================
def create_pdf_08_logbook():
    filename = os.path.join(OUTPUT_DIR, "08_diario_di_bordo.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Diario di Bordo", "Registra la tua missione spaziale!", 3, AMBER)
    draw_footer(c, "Scheda 8 di 10")
    
    # Mission details box
    c.setFillColor(LIGHT_ORANGE)
    c.roundRect(1.5*cm, height - 9*cm, width - 3*cm, 4.5*cm, 10, fill=1, stroke=0)
    
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 11)
    
    fields = [
        ("Nome Astronauta:", 5*cm),
        ("Nome Navetta:", 5*cm),
        ("Data della Missione:", 6*cm),
        ("Destinazione:", 5*cm),
    ]
    
    y = height - 5*cm
    for field, line_len in fields:
        c.drawString(2*cm, y, field)
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.line(2*cm + 4.5*cm, y, 2*cm + 4.5*cm + line_len, y)
        y -= 1*cm
    
    # Log entries
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1.5*cm, height - 10.5*cm, "Registro delle Attività:")
    
    times = ["08:00", "10:00", "12:00", "14:00", "16:00", "18:00"]
    y = height - 12*cm
    
    for time in times:
        c.setFillColor(AMBER)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(2*cm, y, time)
        
        c.setStrokeColor(LIGHT_GRAY)
        c.setLineWidth(1)
        c.line(4*cm, y, width - 2*cm, y)
        
        y -= 1.3*cm
    
    # Notes section
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(1.5*cm, 6*cm, "Note importanti:")
    
    for i in range(3):
        c.setStrokeColor(LIGHT_GRAY)
        c.line(2*cm, 5*cm - i*0.8*cm, width - 2*cm, 5*cm - i*0.8*cm)
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 9: Countdown Calculator
# ============================================
def create_pdf_09_countdown():
    filename = os.path.join(OUTPUT_DIR, "09_conto_alla_rovescia.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    draw_header(c, "Calcola il Conto alla Rovescia", "Prepara il lancio del tuo razzo!", 3, AMBER)
    draw_footer(c, "Scheda 9 di 10")
    
    # Story introduction
    c.setFillColor(LIGHT_CYAN)
    c.roundRect(1.5*cm, height - 8*cm, width - 3*cm, 3*cm, 10, fill=1, stroke=0)
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 11)
    c.drawString(2*cm, height - 5.5*cm, "Il tuo razzo sta per partire! Completa il conto alla rovescia")
    c.drawString(2*cm, height - 6.3*cm, "scrivendo i numeri mancanti e poi... DECOLLO!")
    
    # Countdown exercise
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1.5*cm, height - 9.5*cm, "Completa la sequenza:")
    
    # Countdown numbers with gaps
    countdown_exercises = [
        [10, "_", 8, "_", 6, "_", 4, "_", 2, "_", "LANCIO!"],
        [20, 18, "_", 14, "_", 10, "_", 6, "_", 2, "LANCIO!"],
        [15, "_", "_", 12, "_", "_", 9, "_", "_", 6, "...3, 2, 1!"],
    ]
    
    y = height - 11*cm
    for i, countdown in enumerate(countdown_exercises):
        c.setFillColor(AMBER)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(2*cm, y, f"Esercizio {i+1}:")
        
        x = 4.5*cm
        c.setFont("Helvetica-Bold", 16)
        for num in countdown:
            if num == "_":
                c.setStrokeColor(ORANGE)
                c.setLineWidth(2)
                c.rect(x - 0.3*cm, y - 0.4*cm, 1.2*cm, 1*cm, fill=0, stroke=1)
            else:
                c.setFillColor(SLATE)
                c.drawString(x, y, str(num))
            x += 1.5*cm
        
        y -= 2.5*cm
    
    # Math challenge
    c.setFillColor(LIGHT_YELLOW)
    c.roundRect(1.5*cm, 2*cm, width - 3*cm, 5*cm, 10, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2*cm, 6.2*cm, "Sfida Matematica Spaziale:")
    
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 11)
    problems = [
        "• Se il razzo parte tra 10 minuti e sono passati 4, quanti ne mancano? ___",
        "• Hai 5 astronauti e ne arrivano altri 3. Quanti siete in totale? ___",
        "• La missione dura 7 giorni. Oggi è il giorno 3. Quanti giorni mancano? ___"
    ]
    
    y = 5.3*cm
    for problem in problems:
        c.drawString(2*cm, y, problem)
        y -= 0.9*cm
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# PDF 10: Astronaut Certificate
# ============================================
def create_pdf_10_certificate():
    filename = os.path.join(OUTPUT_DIR, "10_certificato_astronauta.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    # Decorative border
    c.setStrokeColor(AMBER)
    c.setLineWidth(4)
    c.rect(1*cm, 1*cm, width - 2*cm, height - 2*cm, fill=0, stroke=1)
    
    c.setStrokeColor(ORANGE)
    c.setLineWidth(2)
    c.rect(1.3*cm, 1.3*cm, width - 2.6*cm, height - 2.6*cm, fill=0, stroke=1)
    
    # Stars decoration
    for i in range(8):
        x = 2*cm + i * 2.3*cm
        draw_star(c, x, height - 2.5*cm, 0.4*cm, AMBER)
        draw_star(c, x, 2.5*cm, 0.4*cm, AMBER)
    
    # Header
    c.setFillColor(ORANGE)
    c.setFont("Helvetica-Bold", 32)
    c.drawCentredString(width/2, height - 5*cm, "CERTIFICATO")
    
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 6.5*cm, "DI ASTRONAUTA")
    
    # Main text
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 14)
    c.drawCentredString(width/2, height - 9*cm, "Si certifica che")
    
    # Name line
    c.setStrokeColor(SLATE)
    c.setLineWidth(1)
    c.line(4*cm, height - 11*cm, width - 4*cm, height - 11*cm)
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(width/2, height - 11.8*cm, "(scrivi il tuo nome)")
    
    # Achievement text
    c.setFont("Helvetica", 14)
    c.drawCentredString(width/2, height - 13.5*cm, "ha completato con successo")
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(CYAN)
    c.drawCentredString(width/2, height - 15*cm, "MISSIONI NELLO SPAZIO")
    
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 14)
    c.drawCentredString(width/2, height - 16.5*cm, "dimostrando coraggio, curiosità e intelligenza")
    c.drawCentredString(width/2, height - 17.5*cm, "degni di un vero esploratore spaziale!")
    
    # Badges earned
    c.setFillColor(SLATE)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width/2, height - 20*cm, "Badge Conquistati:")
    
    badges = ["Esploratore", "Astronauta", "Comandante"]
    badge_colors = [ORANGE, CYAN, AMBER]
    
    for i, (badge, color) in enumerate(zip(badges, badge_colors)):
        x = width/2 - 4*cm + i * 4*cm
        c.setFillColor(color)
        c.circle(x, height - 22*cm, 1*cm, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(x, height - 22.2*cm, "★")
        c.setFillColor(SLATE)
        c.setFont("Helvetica", 9)
        c.drawCentredString(x, height - 23.5*cm, badge)
    
    # Date and signature
    c.setFillColor(SLATE)
    c.setFont("Helvetica", 11)
    c.drawString(2.5*cm, 4*cm, "Data: _________________")
    c.drawRightString(width - 2.5*cm, 4*cm, "Firma del Comandante")
    
    c.setStrokeColor(SLATE)
    c.line(width - 7*cm, 4*cm, width - 2.5*cm, 4*cm)
    
    # Footer
    c.setFillColor(HexColor("#94A3B8"))
    c.setFont("Helvetica", 9)
    c.drawCentredString(width/2, 2*cm, "Missioni nello Spazio © 2025 - Tutti i diritti riservati")
    
    c.save()
    print(f"Created: {filename}")

# ============================================
# Generate All PDFs
# ============================================
def generate_all_pdfs():
    """Generate all 10 PDFs for the Space Missions kit"""
    print("=" * 50)
    print("Generating Space Missions Educational PDFs...")
    print("=" * 50)
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    create_pdf_01_solar_system()
    create_pdf_02_planet_quiz()
    create_pdf_03_paper_rocket()
    create_pdf_04_space_suit()
    create_pdf_05_space_menu()
    create_pdf_06_maze()
    create_pdf_07_moon_phases()
    create_pdf_08_logbook()
    create_pdf_09_countdown()
    create_pdf_10_certificate()
    
    print("=" * 50)
    print("All 10 PDFs generated successfully!")
    print(f"Location: {OUTPUT_DIR}")
    print("=" * 50)

if __name__ == "__main__":
    generate_all_pdfs()
