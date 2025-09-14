import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Marketing Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_and_process_data():
    """Load and process all datasets"""
    
    # Load datasets
    business = pd.read_csv('business.csv')
    facebook = pd.read_csv('Facebook.csv')
    google = pd.read_csv('Google.csv')
    tiktok = pd.read_csv('TikTok.csv')
    
    # Convert date columns
    business['date'] = pd.to_datetime(business['date'])
    facebook['date'] = pd.to_datetime(facebook['date'])
    google['date'] = pd.to_datetime(google['date'])
    tiktok['date'] = pd.to_datetime(tiktok['date'])
    
    # Add platform column to marketing data
    facebook['platform'] = 'Facebook'
    google['platform'] = 'Google'
    tiktok['platform'] = 'TikTok'
    
    # Combine all marketing data
    marketing_data = pd.concat([facebook, google, tiktok], ignore_index=True)
    
    # Calculate marketing metrics
    marketing_data['ctr'] = (marketing_data['clicks'] / marketing_data['impression'] * 100).round(2)
    marketing_data['cpc'] = (marketing_data['spend'] / marketing_data['clicks']).round(2)
    marketing_data['roas'] = (marketing_data['attributed revenue'] / marketing_data['spend']).round(2)
    marketing_data['cpm'] = (marketing_data['spend'] / marketing_data['impression'] * 1000).round(2)
    
    # Daily aggregated marketing data
    daily_marketing = marketing_data.groupby('date').agg({
        'impression': 'sum',
        'clicks': 'sum',
        'spend': 'sum',
        'attributed revenue': 'sum'
    }).reset_index()
    
    daily_marketing['ctr'] = (daily_marketing['clicks'] / daily_marketing['impression'] * 100).round(2)
    daily_marketing['cpc'] = (daily_marketing['spend'] / daily_marketing['clicks']).round(2)
    daily_marketing['roas'] = (daily_marketing['attributed revenue'] / daily_marketing['spend']).round(2)
    
    # Merge business and marketing data
    combined_data = pd.merge(business, daily_marketing, on='date', how='left')
    
    # Calculate additional business metrics
    combined_data['revenue_per_order'] = (combined_data['total revenue'] / combined_data['# of orders']).round(2)
    combined_data['profit_margin'] = (combined_data['gross profit'] / combined_data['total revenue'] * 100).round(2)
    combined_data['marketing_attribution_rate'] = (combined_data['attributed revenue'] / combined_data['total revenue'] * 100).round(2)
    
    # Platform-level aggregated data
    platform_data = marketing_data.groupby(['platform', 'date']).agg({
        'impression': 'sum',
        'clicks': 'sum',
        'spend': 'sum',
        'attributed revenue': 'sum'
    }).reset_index()
    
    platform_data['ctr'] = (platform_data['clicks'] / platform_data['impression'] * 100).round(2)
    platform_data['cpc'] = (platform_data['spend'] / platform_data['clicks']).round(2)
    platform_data['roas'] = (platform_data['attributed revenue'] / platform_data['spend']).round(2)
    
    # Tactic-level aggregated data
    tactic_data = marketing_data.groupby(['platform', 'tactic', 'date']).agg({
        'impression': 'sum',
        'clicks': 'sum',
        'spend': 'sum',
        'attributed revenue': 'sum'
    }).reset_index()
    
    tactic_data['ctr'] = (tactic_data['clicks'] / tactic_data['impression'] * 100).round(2)
    tactic_data['cpc'] = (tactic_data['spend'] / tactic_data['clicks']).round(2)
    tactic_data['roas'] = (tactic_data['attributed revenue'] / tactic_data['spend']).round(2)
    
    return business, marketing_data, combined_data, platform_data, tactic_data

def create_kpi_cards(combined_data):
    """Create KPI cards for the dashboard"""
    
    # Calculate key metrics
    total_revenue = combined_data['total revenue'].sum()
    total_spend = combined_data['spend'].sum()
    total_attributed_revenue = combined_data['attributed revenue'].sum()
    avg_roas = combined_data['roas'].mean()
    total_orders = combined_data['# of orders'].sum()
    total_new_customers = combined_data['new customers'].sum()
    avg_profit_margin = combined_data['profit_margin'].mean()
    marketing_attribution_rate = (total_attributed_revenue / total_revenue * 100)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Revenue",
            value=f"${total_revenue:,.0f}",
            delta=None
        )
    
    with col2:
        st.metric(
            label="Total Marketing Spend",
            value=f"${total_spend:,.0f}",
            delta=None
        )
    
    with col3:
        st.metric(
            label="Average ROAS",
            value=f"{avg_roas:.2f}x",
            delta=None
        )
    
    with col4:
        st.metric(
            label="Marketing Attribution Rate",
            value=f"{marketing_attribution_rate:.1f}%",
            delta=None
        )
    
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.metric(
            label="Total Orders",
            value=f"{total_orders:,}",
            delta=None
        )
    
    with col6:
        st.metric(
            label="New Customers",
            value=f"{total_new_customers:,}",
            delta=None
        )
    
    with col7:
        st.metric(
            label="Avg Profit Margin",
            value=f"{avg_profit_margin:.1f}%",
            delta=None
        )
    
    with col8:
        st.metric(
            label="Attributed Revenue",
            value=f"${total_attributed_revenue:,.0f}",
            delta=None
        )

def create_revenue_trend_chart(combined_data):
    """Create revenue trend chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=combined_data['date'],
        y=combined_data['total revenue'],
        mode='lines+markers',
        name='Total Revenue',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=6)
    ))
    
    fig.add_trace(go.Scatter(
        x=combined_data['date'],
        y=combined_data['attributed revenue'],
        mode='lines+markers',
        name='Attributed Revenue',
        line=dict(color='#ff7f0e', width=3),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title="Revenue Trends Over Time",
        xaxis_title="Date",
        yaxis_title="Revenue ($)",
        hovermode='x unified',
        height=400
    )
    
    return fig

def create_platform_performance_chart(platform_data):
    """Create platform performance comparison chart"""
    platform_summary = platform_data.groupby('platform').agg({
        'spend': 'sum',
        'attributed revenue': 'sum',
        'roas': 'mean',
        'ctr': 'mean'
    }).reset_index()
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Spend by Platform', 'Revenue by Platform', 'ROAS by Platform', 'CTR by Platform'),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )
    
    platforms = platform_summary['platform']
    
    # Spend
    fig.add_trace(
        go.Bar(x=platforms, y=platform_summary['spend'], name='Spend', marker_color='#1f77b4'),
        row=1, col=1
    )
    
    # Revenue
    fig.add_trace(
        go.Bar(x=platforms, y=platform_summary['attributed revenue'], name='Revenue', marker_color='#ff7f0e'),
        row=1, col=2
    )
    
    # ROAS
    fig.add_trace(
        go.Bar(x=platforms, y=platform_summary['roas'], name='ROAS', marker_color='#2ca02c'),
        row=2, col=1
    )
    
    # CTR
    fig.add_trace(
        go.Bar(x=platforms, y=platform_summary['ctr'], name='CTR', marker_color='#d62728'),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=False)
    fig.update_xaxes(title_text="Platform", row=2, col=1)
    fig.update_xaxes(title_text="Platform", row=2, col=2)
    fig.update_yaxes(title_text="Spend ($)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($)", row=1, col=2)
    fig.update_yaxes(title_text="ROAS", row=2, col=1)
    fig.update_yaxes(title_text="CTR (%)", row=2, col=2)
    
    return fig

def create_tactic_analysis_chart(tactic_data):
    """Create tactic analysis chart"""
    tactic_summary = tactic_data.groupby(['platform', 'tactic']).agg({
        'spend': 'sum',
        'attributed revenue': 'sum',
        'roas': 'mean',
        'ctr': 'mean'
    }).reset_index()
    
    # Create a combined platform-tactic label
    tactic_summary['platform_tactic'] = tactic_summary['platform'] + ' - ' + tactic_summary['tactic']
    
    fig = px.scatter(
        tactic_summary,
        x='spend',
        y='attributed revenue',
        size='roas',
        color='platform',
        hover_data=['ctr'],
        title="Tactic Performance: Spend vs Revenue (Size = ROAS)",
        labels={'spend': 'Total Spend ($)', 'attributed revenue': 'Attributed Revenue ($)'}
    )
    
    fig.update_layout(height=500)
    
    return fig

def create_roas_trend_chart(platform_data):
    """Create ROAS trend chart by platform"""
    fig = go.Figure()
    
    for platform in platform_data['platform'].unique():
        platform_df = platform_data[platform_data['platform'] == platform]
        fig.add_trace(go.Scatter(
            x=platform_df['date'],
            y=platform_df['roas'],
            mode='lines+markers',
            name=platform,
            line=dict(width=2),
            marker=dict(size=4)
        ))
    
    fig.update_layout(
        title="ROAS Trends by Platform",
        xaxis_title="Date",
        yaxis_title="ROAS",
        hovermode='x unified',
        height=400
    )
    
    return fig

def create_conversion_funnel_chart(combined_data):
    """Create conversion funnel chart"""
    funnel_data = {
        'Stage': ['Impressions', 'Clicks', 'Orders', 'Revenue'],
        'Count': [
            combined_data['impression'].sum(),
            combined_data['clicks'].sum(),
            combined_data['# of orders'].sum(),
            combined_data['total revenue'].sum()
        ]
    }
    
    fig = go.Figure(go.Funnel(
        y=funnel_data['Stage'],
        x=funnel_data['Count'],
        textinfo="value+percent initial",
        marker=dict(color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
    ))
    
    fig.update_layout(
        title="Marketing Conversion Funnel",
        height=400
    )
    
    return fig

def main():
    """Main dashboard function"""
    
    # Header
    st.markdown('<h1 class="main-header">📊 Marketing Intelligence Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    business, marketing_data, combined_data, platform_data, tactic_data = load_and_process_data()
    
    # Sidebar filters
    st.sidebar.header("Filters")
    
    # Date range filter
    min_date = combined_data['date'].min()
    max_date = combined_data['date'].max()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) == 2:
        start_date, end_date = date_range
        combined_data = combined_data[(combined_data['date'] >= pd.to_datetime(start_date)) & 
                                    (combined_data['date'] <= pd.to_datetime(end_date))]
        platform_data = platform_data[(platform_data['date'] >= pd.to_datetime(start_date)) & 
                                     (platform_data['date'] <= pd.to_datetime(end_date))]
        tactic_data = tactic_data[(tactic_data['date'] >= pd.to_datetime(start_date)) & 
                                 (tactic_data['date'] <= pd.to_datetime(end_date))]
    
    # Platform filter
    platforms = st.sidebar.multiselect(
        "Select Platforms",
        options=marketing_data['platform'].unique(),
        default=marketing_data['platform'].unique()
    )
    
    if platforms:
        platform_data = platform_data[platform_data['platform'].isin(platforms)]
        tactic_data = tactic_data[tactic_data['platform'].isin(platforms)]
    
    # Main content
    st.markdown('<div class="section-header">📈 Key Performance Indicators</div>', unsafe_allow_html=True)
    create_kpi_cards(combined_data)
    
    st.markdown('<div class="section-header">💰 Revenue Analysis</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(create_revenue_trend_chart(combined_data), use_container_width=True)
    
    with col2:
        st.plotly_chart(create_conversion_funnel_chart(combined_data), use_container_width=True)
    
    st.markdown('<div class="section-header">🎯 Platform Performance</div>', unsafe_allow_html=True)
    st.plotly_chart(create_platform_performance_chart(platform_data), use_container_width=True)
    
    st.markdown('<div class="section-header">📊 Tactic Analysis</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(create_tactic_analysis_chart(tactic_data), use_container_width=True)
    
    with col2:
        st.plotly_chart(create_roas_trend_chart(platform_data), use_container_width=True)
    
    # Data tables
    st.markdown('<div class="section-header">📋 Detailed Data</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Platform Summary", "Tactic Summary", "Daily Performance"])
    
    with tab1:
        platform_summary = platform_data.groupby('platform').agg({
            'spend': 'sum',
            'attributed revenue': 'sum',
            'roas': 'mean',
            'ctr': 'mean',
            'cpc': 'mean'
        }).round(2)
        st.dataframe(platform_summary)
    
    with tab2:
        tactic_summary = tactic_data.groupby(['platform', 'tactic']).agg({
            'spend': 'sum',
            'attributed revenue': 'sum',
            'roas': 'mean',
            'ctr': 'mean',
            'cpc': 'mean'
        }).round(2)
        st.dataframe(tactic_summary)
    
    with tab3:
        daily_summary = combined_data[['date', 'total revenue', 'attributed revenue', 'spend', 'roas', '# of orders', 'new customers']].round(2)
        st.dataframe(daily_summary)

if __name__ == "__main__":
    main()
