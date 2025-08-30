import pandas as pd
import dash
import dash_bootstrap_components as dbc
from dash import html, dcc, Input, Output, State, dash_table
import plotly.express as px
import plotly.graph_objs as go
import numpy as np

# Read the CSV file
df = pd.read_csv('churn.csv')

# Define purple color palette
THEME_COLORS = {
    'primary': '#9C27B0',
    'primary_dark': '#7B1FA2',
    'primary_light': '#E1BEE7',
    'accent': '#AB47BC',
    'background': '#F3E5F5',
    'text': '#4A148C',
    'success': '#43A047',
    'danger': '#E53935',
    'warning': '#FB8C00',
    'info': '#1E88E5'
}

# Initialize the Dash app with MATERIA theme for a modern look
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.MATERIA])

# Custom CSS for animations and purple theme
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Telecom Customer Insights Dashboard</title>
        {%favicon%}
        {%css%}
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
            
            :root {
                --primary-color: #9C27B0;
                --primary-dark: #7B1FA2;
                --primary-light: #E1BEE7;
                --background: #F3E5F5;
                --card-background: rgba(255, 255, 255, 0.9);
                --text-color: #4A148C;
                --shadow: 0 4px 6px rgba(156, 39, 176, 0.1);
            }
            
            body {
                background: linear-gradient(135deg, #F3E5F5 0%, #F8BBD0 100%);
                font-family: 'Poppins', sans-serif;
                color: var(--text-color);
                min-height: 100vh;
            }
            
            .card {
                background: var(--card-background);
                backdrop-filter: blur(10px);
                border: none;
                border-radius: 20px;
                box-shadow: var(--shadow);
                transition: all 0.3s ease;
                animation: fadeIn 0.6s ease-out;
            }
            
            .card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 16px rgba(156, 39, 176, 0.2);
            }
            
            .card-header {
                background: transparent;
                border-bottom: 2px solid var(--primary-light);
                padding: 1.5rem;
            }
            
            .btn-primary {
                background: var(--primary-color);
                border: none;
                border-radius: 30px;
                font-weight: 500;
                transition: all 0.3s ease;
            }
            
            .btn-primary:hover {
                background: var(--primary-dark);
                transform: scale(1.05);
                box-shadow: 0 4px 8px rgba(156, 39, 176, 0.3);
            }
            
            .btn-secondary {
                background: var(--primary-light);
                color: var(--primary-dark);
                border: none;
                border-radius: 30px;
                font-weight: 500;
                transition: all 0.3s ease;
            }
            
            .btn-secondary:hover {
                background: var(--primary-color);
                color: white;
                transform: scale(1.05);
                box-shadow: 0 4px 8px rgba(156, 39, 176, 0.3);
            }
            
            .dropdown {
                border-radius: 15px;
            }
            
            .Select-control {
                border-radius: 15px !important;
                border-color: var(--primary-light) !important;
                transition: all 0.3s ease;
            }
            
            .Select-control:hover {
                border-color: var(--primary-color) !important;
                box-shadow: 0 0 10px rgba(156, 39, 176, 0.2);
            }
            
            .Select-menu-outer {
                border-radius: 15px !important;
                border: 1px solid var(--primary-light) !important;
                margin-top: 5px;
            }
            
            .metric-card {
                background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-dark) 100%);
                color: white;
                border-radius: 15px;
                padding: 1.5rem;
                margin-bottom: 1rem;
                transition: all 0.3s ease;
            }
            
            .metric-card:hover {
                transform: translateY(-3px);
                box-shadow: 0 6px 12px rgba(156, 39, 176, 0.3);
            }
            
            .plot-container {
                background: white;
                border-radius: 15px;
                padding: 1rem;
                margin-bottom: 1rem;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                transition: all 0.3s ease;
            }
            
            .plot-container:hover {
                transform: translateY(-3px);
                box-shadow: 0 6px 12px rgba(156, 39, 176, 0.2);
            }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            
            @keyframes slideIn {
                from { transform: translateX(-100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            
            @keyframes pulse {
                0% { transform: scale(1); }
                50% { transform: scale(1.05); }
                100% { transform: scale(1); }
            }
            
            .animated-logo {
                animation: pulse 2s infinite;
            }
            
            .status-badge {
                border-radius: 20px;
                padding: 5px 15px;
                font-weight: 500;
                display: inline-block;
                animation: fadeIn 0.5s ease-out;
            }
            
            .churn-yes {
                background: linear-gradient(45deg, #E53935, #FF5252);
                color: white;
            }
            
            .churn-no {
                background: linear-gradient(45deg, #43A047, #66BB6A);
                color: white;
            }
            
            .customer-info-item {
                border-left: 3px solid var(--primary-color);
                padding-left: 10px;
                margin-bottom: 10px;
                transition: all 0.3s ease;
            }
            
            .customer-info-item:hover {
                transform: translateX(5px);
                background: rgba(156, 39, 176, 0.05);
            }
            
            .loading-wrapper {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
            }
            
            .nav-tabs .nav-link.active {
                background-color: var(--primary-color) !important;
                color: white !important;
                border-radius: 10px 10px 0 0;
            }
            
            .nav-tabs .nav-link {
                color: var(--primary-color);
                transition: all 0.3s ease;
            }
            
            .nav-tabs .nav-link:hover {
                color: var(--primary-dark);
                background-color: var(--primary-light);
            }
            
            .metric-icon {
                font-size: 2rem;
                margin-bottom: 10px;
                background: white;
                border-radius: 50%;
                width: 60px;
                height: 60px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: var(--primary-color);
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }
            
            .chart-title {
                color: var(--primary-color);
                font-weight: 600;
                margin-bottom: 1rem;
                text-align: center;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# App layout with enhanced styling and animations
app.layout = dbc.Container([
    # Animated Header
    dbc.Row([
        dbc.Col(html.Div([
            html.I(className="fas fa-chart-line fa-3x mb-3 animated-logo", 
                   style={'color': THEME_COLORS['primary']}),
            html.H1("Telecom Customer Insights Dashboard", 
                    className="text-center mb-4",
                    style={'color': THEME_COLORS['primary'], 'fontWeight': '700'}),
            html.P("Analyze customer data with advanced visualizations and insights",
                   className="text-center text-muted",
                   style={'fontWeight': '300'})
        ], className="text-center py-5"), width=12)
    ]),
    
    # Search and Random Customer Section
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Div([
                        dbc.Label("Customer ID:", 
                                  style={'color': THEME_COLORS['text'], 'fontWeight': '500'}),
                        dcc.Dropdown(
                            id='customer-id-dropdown',
                            options=[{'label': f"{cid} - {df[df['customerID']==cid]['gender'].values[0]}", 
                                      'value': cid} for cid in df['customerID'].unique()],
                            placeholder="Type or select a Customer ID",
                            clearable=True,
                            searchable=True,
                            className="mb-3"
                        ),
                        dbc.Row([
                            dbc.Col(dbc.Button("🔍 Search", id='search-button', color="primary", 
                                               className="w-100 py-2", size="lg"), width=6),
                            dbc.Col(dbc.Button("🎲 Random", id='random-button', color="secondary", 
                                               className="w-100 py-2", size="lg"), width=6)
                        ], className="gap-2")
                    ])
                ])
            ], className="shadow-lg mb-4")
        ], width=8, className="mx-auto")
    ]),
    
    # Error Message
    dbc.Row([
        dbc.Col(dcc.Loading(
            html.Div(id='error-message', className="text-danger text-center"),
            type="circle",
            color=THEME_COLORS['primary']
        ), width=12)
    ]),
    
    # Customer Details and Visualizations
    dbc.Row([
        # Customer Details Column
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H4("Customer Profile", className="text-center", 
                                       style={'color': THEME_COLORS['primary'], 'fontWeight': '600'})),
                dbc.CardBody(dcc.Loading(
                    id='customer-details',
                    type="circle",
                    color=THEME_COLORS['primary']
                ))
            ], className="mb-4 shadow-lg")
        ], width=4),
        
        # Visualizations Column
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H4("Customer Analytics", className="text-center",
                                       style={'color': THEME_COLORS['primary'], 'fontWeight': '600'})),
                dbc.CardBody([
                    dbc.Tabs([
                        dbc.Tab(label="📊 Financial Overview", tab_id="tab-finance", children=[
                            dbc.Row([
                                dbc.Col(dcc.Loading(
                                    dcc.Graph(id='charges-pie'),
                                    type="circle",
                                    color=THEME_COLORS['primary']
                                ), width=6),
                                dbc.Col(dcc.Loading(
                                    dcc.Graph(id='contract-bar'),
                                    type="circle",
                                    color=THEME_COLORS['primary']
                                ), width=6)
                            ], className="mt-3")
                        ]),
                        dbc.Tab(label="🛠️ Services Analysis", tab_id="tab-services", children=[
                            dbc.Row([
                                dbc.Col(dcc.Loading(
                                    dcc.Graph(id='services-bar'),
                                    type="circle",
                                    color=THEME_COLORS['primary']
                                ), width=12)
                            ], className="mt-3")
                        ]),
                        dbc.Tab(label="⏳ Customer Tenure", tab_id="tab-tenure", children=[
                            dbc.Row([
                                dbc.Col(dcc.Loading(
                                    dcc.Graph(id='tenure-pie'),
                                    type="circle",
                                    color=THEME_COLORS['primary']
                                ), width=12)
                            ], className="mt-3")
                        ])
                    ])
                ])
            ], className="shadow-lg")
        ], width=8)
    ]),
    
    # Add FontAwesome for icons
    html.Link(
        rel='stylesheet',
        href='https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css'
    )
], fluid=True, style={'padding': '0 2rem'})

# Helper function to create metric card
def create_metric_card(icon, title, value, color=THEME_COLORS['primary']):
    return html.Div([
        html.Div(html.I(className=f"fas {icon}"), className="metric-icon", 
                 style={'color': color}),
        html.H6(title, style={'fontWeight': '500', 'color': 'white'}),
        html.H4(value, style={'fontWeight': '700', 'color': 'white'})
    ], className="metric-card text-center")

# Callback to update customer details and charts
@app.callback(
    [Output('customer-details', 'children'),
     Output('error-message', 'children'),
     Output('charges-pie', 'figure'),
     Output('services-bar', 'figure'),
     Output('tenure-pie', 'figure'),
     Output('contract-bar', 'figure')],
    [Input('search-button', 'n_clicks'),
     Input('random-button', 'n_clicks')],
    [State('customer-id-dropdown', 'value')]
)
def update_customer_info(search_clicks, random_clicks, customer_id):
    # Determine which button was clicked
    ctx = dash.callback_context
    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    # If random button is clicked or no specific ID is provided
    if trigger_id == 'random-button' or (trigger_id == 'search-button' and not customer_id):
        customer = df.sample(1).iloc[0]
    else:
        # Search for specific customer
        customer = df[df['customerID'] == customer_id]
        if customer.empty:
            return [], "⚠️ Customer not found. Please check the ID and try again.", {}, {}, {}, {}
        customer = customer.iloc[0]
    
    # Customer Details with enhanced styling
    details = [
        html.Div([
            html.H5(f"Customer ID: {customer['customerID']}", 
                    className="text-bold mb-3", 
                    style={'color': THEME_COLORS['primary'], 'fontWeight': '600'}),
            html.Div([
                html.Strong("Churn Status: "),
                html.Span(customer['Churn'], 
                          className=f"status-badge churn-{'yes' if customer['Churn'] == 'Yes' else 'no'}")
            ], className="mb-4"),
            html.Hr(style={'borderColor': THEME_COLORS['primary_light']}),
            
            # Key Metrics
            dbc.Row([
                dbc.Col(create_metric_card('fa-dollar-sign', 'Monthly Charges', 
                                           f"${customer['MonthlyCharges']:.2f}",
                                           THEME_COLORS['success']), width=6),
                dbc.Col(create_metric_card('fa-calendar-alt', 'Tenure', 
                                           f"{customer['tenure']} months",
                                           THEME_COLORS['info']), width=6)
            ], className="mb-3"),
            
            # Customer Information
            html.Div([
                create_info_item('fa-user', 'Gender', customer['gender']),
                create_info_item('fa-user-tie', 'Senior Citizen', 
                                 'Yes' if customer['SeniorCitizen'] == 1 else 'No'),
                create_info_item('fa-heart', 'Partner', customer['Partner']),
                create_info_item('fa-child', 'Dependents', customer['Dependents']),
                create_info_item('fa-file-contract', 'Contract', customer['Contract']),
                create_info_item('fa-credit-card', 'Payment Method', customer['PaymentMethod']),
                create_info_item('fa-money-bill-wave', 'Total Charges', 
                                 f"${float(customer['TotalCharges']):.2f}")
            ])
        ])
    ]
    
    # Enhanced Charges Pie Chart
    charges_fig = px.pie(
        values=[customer['MonthlyCharges'], 
                float(customer['TotalCharges']) - float(customer['MonthlyCharges'])],
        names=['Monthly Charges', 'Cumulative Charges'],
        title='Charges Breakdown',
        color_discrete_sequence=[THEME_COLORS['primary'], THEME_COLORS['primary_light']],
        hole=0.4  # Make it a donut chart
    )
    charges_fig.update_traces(textposition='inside', textinfo='percent+label')
    charges_fig.update_layout(showlegend=True, title_x=0.5, paper_bgcolor='rgba(0,0,0,0)', 
                              plot_bgcolor='rgba(0,0,0,0)')
    
    # Enhanced Services Bar Chart
    services = ['PhoneService', 'MultipleLines', 'OnlineSecurity', 
                'OnlineBackup', 'DeviceProtection', 'TechSupport']
    service_icons = ['fa-phone', 'fa-phone-volume', 'fa-shield-alt', 
                     'fa-cloud-upload-alt', 'fa-mobile-alt', 'fa-headset']
    services_data = [1 if customer[service] == 'Yes' else 0 for service in services]
    
    services_fig = go.Figure(data=[
        go.Bar(
            x=[f"<i class='fas {icon}'></i> {service}" for icon, service in zip(service_icons, services)],
            y=services_data,
            marker_color=[THEME_COLORS['primary'] if d else THEME_COLORS['primary_light'] 
                          for d in services_data],
            text=['Active' if d else 'Inactive' for d in services_data],
            textposition='auto'
        )
    ])
    services_fig.update_layout(
        title='Service Utilization', 
        yaxis_range=[0, 1.2],
        showlegend=False,
        title_x=0.5,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis_title='Status',
        xaxis_title=''
    )
    services_fig.update_xaxes(tickangle=45)
    
    # Enhanced Tenure Pie Chart
    tenure = int(customer['tenure'])
    max_tenure = 72  # 6 years
    tenure_fig = px.pie(
        values=[tenure, max_tenure - tenure],
        names=['Customer Tenure', 'Potential Tenure'],
        title=f'Customer Loyalty ({tenure} months)',
        color_discrete_sequence=[THEME_COLORS['primary'], THEME_COLORS['background']],
        hole=0.6  # Make it a donut chart
    )
    tenure_fig.update_traces(textposition='inside', textinfo='percent+label')
    tenure_fig.update_layout(showlegend=True, title_x=0.5, paper_bgcolor='rgba(0,0,0,0)', 
                             plot_bgcolor='rgba(0,0,0,0)')
    
    # Enhanced Contract Bar Chart
    contract_types = ['Month-to-month', 'One year', 'Two year']
    contract_data = [1 if customer['Contract'] == ct else 0 for ct in contract_types]
    
    contract_fig = go.Figure(data=[
        go.Bar(
            x=contract_types,
            y=contract_data,
            marker_color=[THEME_COLORS['primary'] if d else THEME_COLORS['primary_light'] 
                          for d in contract_data],
            text=['Active' if d else 'Not Selected' for d in contract_data],
            textposition='auto'
        )
    ])
    contract_fig.update_layout(
        title='Contract Type', 
        yaxis_range=[0, 1.2],
        showlegend=False,
        title_x=0.5,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis_title='Status',
        xaxis_title='Contract Duration'
    )
    
    return details, "", charges_fig, services_fig, tenure_fig, contract_fig

# Helper function to create info items with icons
def create_info_item(icon, label, value):
    return html.Div([
        html.I(className=f"fas {icon} me-2", style={'color': THEME_COLORS['primary']}),
        html.Strong(f"{label}: ", style={'color': THEME_COLORS['text']}),
        html.Span(str(value))
    ], className="customer-info-item p-2 rounded mb-2")

# Callback to automatically update visualizations when dropdown changes
@app.callback(
    [Output('customer-details', 'children', allow_duplicate=True),
     Output('error-message', 'children', allow_duplicate=True),
     Output('charges-pie', 'figure', allow_duplicate=True),
     Output('services-bar', 'figure', allow_duplicate=True),
     Output('tenure-pie', 'figure', allow_duplicate=True),
     Output('contract-bar', 'figure', allow_duplicate=True)],
    [Input('customer-id-dropdown', 'value')],
    prevent_initial_call=True
)
def update_on_dropdown_change(customer_id):
    if not customer_id:
        return [], "", {}, {}, {}, {}
    
    return update_customer_info(None, None, customer_id)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)