# layout.py
from dash import html, dcc
import dash_bootstrap_components as dbc
from style import CONTENT_STYLE, CARD_STYLE, CARD_HEADER_STYLE, KPI_VALUE_STYLE, COLORS

# Fonction pour injecter le CSS sans utiliser html.Style (évite AttributeError)


def navbar():
    return dbc.NavbarSimple(
        children=[
            dbc.NavItem(dbc.NavLink("ACCUEIL", href="/", active="exact", className="nav-link-custom", style={"color": COLORS['text']})),
            dbc.NavItem(dbc.NavLink("TEMPÉRATURE", href="/temp", active="exact", className="nav-link-custom", style={"color": COLORS['text']})),
            dbc.NavItem(dbc.NavLink("RENOUVELABLE", href="/renewable", active="exact", className="nav-link-custom", style={"color": COLORS['text']})),
            dbc.NavItem(dbc.NavLink("PRÉDICTION", href="/prediction", active="exact", className="nav-link-custom", style={"color": COLORS['text']})),
        ],
        brand="ENERGY DASHBOARD",
        brand_href="/",
        color=COLORS["card_bg"],
        dark=True,
        className="mb-4 shadow",
        style={"borderBottom": f"1px solid {COLORS['grid']}", "padding": "10px 20px"}
    )

def kpi_card(title, id_value, icon=""):
    return dbc.Col(dbc.Card([
        dbc.CardHeader([html.Span(icon, className="me-2"), title], style=CARD_HEADER_STYLE),
        dbc.CardBody([html.H4(id=id_value, children="...", style=KPI_VALUE_STYLE)])
    ], style=CARD_STYLE, className="custom-card"), md=4)

def index_layout():
    return html.Div(style=CONTENT_STYLE, children=[
        # Injection du CSS ici
        navbar(),
        dbc.Container([
            dbc.Row([
                kpi_card("Conso Moyenne", "average-consumption"),
                kpi_card("Temp. Moyenne", "average-temperature"),
                kpi_card("Données Analysées", "days-analyzed"),
            ], className="mb-4"),
            dbc.Row([
                dbc.Col(dbc.Card(dcc.Graph(id="hourly-line-chart", config={'displayModeBar': False}, className="graph-container"), style=CARD_STYLE, className="custom-card"), lg=8),
                dbc.Col(dbc.Card(dcc.Graph(id="weekday-bar-chart", config={'displayModeBar': False}, className="graph-container"), style=CARD_STYLE, className="custom-card"), lg=4),
            ], className="mb-4"),
            dbc.Row(dbc.Col(dbc.Card(dcc.Graph(id="monthly-bar-chart", config={'displayModeBar': False}, className="graph-container"), style=CARD_STYLE, className="custom-card"), width=12)),
        ], fluid=True)
    ])

def temp_layout():
    return html.Div(style=CONTENT_STYLE, children=[
        navbar(),
        dbc.Container([
            dbc.Row([
                kpi_card("Min Temp", "min-temp"),
                kpi_card("Max Temp", "max-temp"),
                kpi_card("Moyenne Temp", "temp-avg"),
            ], className="mb-4"),
            dbc.Row([
                dbc.Col(dbc.Card(dcc.Graph(id="temp-vs-energy", className="graph-container"), style=CARD_STYLE, className="custom-card"), md=6),
                dbc.Col(dbc.Card(dcc.Graph(id="hvac-temp-vs-energy", className="graph-container"), style=CARD_STYLE, className="custom-card"), md=6),
            ], className="mb-4"),
            dbc.Row(dbc.Col(dbc.Card(dcc.Graph(id="temp-humidity-vs-energy", className="graph-container"), style=CARD_STYLE, className="custom-card"), width=12, className="mb-4")),
            dbc.Row(dbc.Col(dbc.Card(dcc.Graph(id="temp-occupancy-footage-vs-energy", className="graph-container"), style=CARD_STYLE, className="custom-card"), width=12)),
        ], fluid=True)
    ])

def renewable_layout():
    return html.Div(style=CONTENT_STYLE, children=[
        navbar(),
        dbc.Container([
            dbc.Row([
                 dbc.Col(dbc.Card([
                    dbc.CardHeader("TAUX DE COUVERTURE RENOUVELABLE", style=CARD_HEADER_STYLE),
                    dbc.CardBody(html.H4(id="renewable-coverage-rate", style=KPI_VALUE_STYLE))
                ], style=CARD_STYLE, className="custom-card"), width=12)
            ], className="mb-4"),
            dbc.Row([
                dbc.Col(dbc.Card(dcc.Graph(id="renewable-hourly-bar", className="graph-container"), style=CARD_STYLE, className="custom-card"), lg=6),
                dbc.Col(dbc.Card(dcc.Graph(id="renewable-rate-line", className="graph-container"), style=CARD_STYLE, className="custom-card"), lg=6),
            ], className="mb-4"),
            dbc.Row(dbc.Col(dbc.Card(dcc.Graph(id="renewable-vs-total-bar", className="graph-container"), style=CARD_STYLE, className="custom-card"), width=12, className="mb-4")),
            dbc.Row(dbc.Col(dbc.Card(dcc.Graph(id="renewable-histogram", className="graph-container"), style=CARD_STYLE, className="custom-card"), width=12)),
        ], fluid=True)
    ])

def prediction_layout():
    input_style = {
        "backgroundColor": COLORS["background"], 
        "color": "white", 
        "border": f"1px solid {COLORS['secondary']}",
        "borderRadius": "8px"
    }
    return html.Div(style=CONTENT_STYLE, children=[
        navbar(),
        dbc.Container([
            dbc.Row(dbc.Col(md=10, lg=8, className="mx-auto", children=[
                dbc.Card([
                    dbc.CardHeader(html.H4("SIMULATEUR D'ÉNERGIE INTELLIGENT", className="m-0"), style=CARD_HEADER_STYLE),
                    dbc.CardBody([
                        html.P("Ajustez les paramètres environnementaux pour estimer la consommation.", 
                               style={"color": "#888", "fontStyle": "italic"}),
                        dbc.Row([
                            dbc.Col([
                                html.Label("Température (°C)", className="mt-2"),
                                dbc.Input(id="temp-input", type="number", value=25, style=input_style)
                            ], md=6),
                            dbc.Col([
                                html.Label("Humidité (%)", className="mt-2"),
                                dbc.Input(id="humidity-input", type="number", value=50, style=input_style)
                            ], md=6),
                        ], className="mb-3"),
                        dbc.Row([
                            dbc.Col([
                                html.Label("Nombre d'occupants", className="mt-2"),
                                dbc.Input(id="occupancy-input", type="number", value=1, style=input_style)
                            ], md=6),
                            dbc.Col([
                                html.Label("Surface (m²)", className="mt-2"),
                                dbc.Input(id="surface-input", type="number", value=100, style=input_style)
                            ], md=6),
                        ], className="mb-3"),
                        html.Hr(style={"borderColor": COLORS["grid"]}),
                        dbc.Row([
                            dbc.Col([dbc.Switch(id="hvac-checkbox", label="CVC (HVAC) Actif", value=True)], md=6),
                            dbc.Col([dbc.Switch(id="lighting-checkbox", label="Éclairage Actif", value=True)], md=6),
                        ], className="mb-4"),
                        dbc.Button(
                            "LANCER LA SIMULATION", 
                            id="predict-btn", 
                            className="w-100 mb-4 btn-hover", # Activation du hover bouton
                            style={
                                "backgroundColor": COLORS["secondary"], 
                                "border": f"1px solid {COLORS['primary']}", 
                                "color": "white",
                                "fontWeight": "bold",
                                "letterSpacing": "2px",
                                "padding": "15px",
                                "borderRadius": "8px"
                            }, 
                        ),
                        dcc.Loading(id="loading-prediction", type="dot", children=html.Div(id="prediction-output"))
                    ])
                ], style=CARD_STYLE, className="custom-card") # Activation du hover carte
            ]))
        ], fluid=True)
    ])