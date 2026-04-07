# style.py

COLORS = {
    "background": "#0C1519",       
    "card_bg": "#162127",         
    "text": "#CF9D7B",             
    "primary": "#CF9D7B",          
    "secondary": "#724B39",        
    "success": "#CF9D7B",          
    "grid": "rgba(207, 157, 123, 0.08)", 
    "white": "#FFFFFF"
}

CONTENT_STYLE = {
    "backgroundColor": COLORS["background"],
    "minHeight": "100vh",
    "color": COLORS["text"],
    "fontFamily": "'Playfair Display', serif",
    "paddingBottom": "2rem"
}

# Style de base des cartes avec ombre initiale
# style.py (Vérifiez ces lignes)
CARD_STYLE = {
    "backgroundColor": COLORS["card_bg"],
    "border": f"1px solid {COLORS['grid']}",
    "borderRadius": "12px",
    "boxShadow": "0 4px 12px rgba(0, 0, 0, 0.4)", # Ombre par défaut
    "color": COLORS["text"],
    "marginBottom": "20px",
    "transition": "all 0.3s ease",

}

CARD_HEADER_STYLE = {
    "backgroundColor": "rgba(0,0,0,0)",
    "borderBottom": f"1px solid {COLORS['grid']}",
    "fontWeight": "bold",
    "textTransform": "uppercase",
    "letterSpacing": "1.5px",
    "color": COLORS["primary"],
    "fontSize": "0.9rem"
}

KPI_VALUE_STYLE = {
    "fontSize": "2.5rem",
    "fontWeight": "bold",
    "color": COLORS["white"],
    "textShadow": "0 2px 4px rgba(0,0,0,0.3)"
}

PLOT_BG = "rgba(0,0,0,0)"
PAPER_BG = "rgba(0,0,0,0)"