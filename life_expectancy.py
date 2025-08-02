import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html, callback
from dash.dependencies import Input, Output

# Inicializace aplikace
app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server  # pro Render.com

# Načtení datasetu
df = pd.read_csv('life_expectancy.csv')

# Layout aplikace
app.layout = html.Div(
    children=[
        html.Div(
            children=[
                html.H2("Očekávaná délka dožití v dané zemi"),
                dcc.Dropdown(
                    id="dropdown-1",
                    options=[{"label": zem, "value": zem} for zem in df["Country"].unique()],
                    value=df["Country"].iloc[0]
                ),
                dcc.Graph(id="graph-1")
            ],
            style={"width": "50%", "color": "red"}
        ),
        html.Div(
            children=[
                html.H2("Vývoj dožití (volně zadaný název země)"),
                dcc.Input(id="dropdown-2", type="text", placeholder="Zadej název země"),
                dcc.Graph(id="graph-2")
            ],
            style={"width": "50%"}
        )
    ],
    style={
        'display': 'flex',
        'margin': '0 auto',
        'width': '100%',
        'gap': '50px',
        "align-items": "start"
    }
)

# Callback pro první graf
@callback(
    Output('graph-1', 'figure'),
    Input('dropdown-1', 'value')
)
def update_graph_1(value):
    df_filtered = df[df['Country'] == value]
    fig = px.bar(
        data_frame=df_filtered,
        x='Country',
        y='Sum of Life Expectancy  (both sexes)',
        title='Odhadovaná délka dožití'
    )
    fig.update_yaxes(range=[0, 100], title="Dožití [roky]")
    fig.update_xaxes(title="Země")
    return fig

# Callback pro druhý graf
@callback(
    Output('graph-2', 'figure'),
    Input('dropdown-2', 'value')
)
def update_graph_2(value):
    if value is None or value not in df['Country'].unique():
        return px.line(title="Země nenalezena nebo nezadána")

    df_filtered = df[df['Country'] == value]
    fig = px.line(
        data_frame=df_filtered,
        x='Year',
        y='Sum of Life Expectancy  (both sexes)',
        title=f"Vývoj dožití pro zemi: {value}"
    )
    return fig

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=3000)