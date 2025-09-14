# Marketing Intelligence Dashboard

A comprehensive BI dashboard for analyzing marketing performance and business outcomes across multiple platforms (Facebook, Google, TikTok).

## Features

- **Real-time KPI Monitoring**: Track key metrics like ROAS, CTR, revenue, and profit margins
- **Multi-Platform Analysis**: Compare performance across Facebook, Google, and TikTok
- **Tactic-Level Insights**: Deep dive into specific marketing tactics and their effectiveness
- **Interactive Visualizations**: Dynamic charts and graphs for better data exploration
- **Date Range Filtering**: Analyze performance over custom time periods
- **Conversion Funnel Analysis**: Visualize the customer journey from impressions to revenue

## Key Metrics Tracked

- **ROAS (Return on Ad Spend)**: Revenue generated per dollar spent
- **CTR (Click-Through Rate)**: Percentage of impressions that result in clicks
- **CPC (Cost Per Click)**: Average cost per click
- **CPM (Cost Per Mille)**: Cost per thousand impressions
- **Marketing Attribution Rate**: Percentage of total revenue attributed to marketing
- **Profit Margins**: Gross profit as percentage of revenue

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Ensure your CSV files are in the same directory:
   - `business.csv`
   - `Facebook.csv`
   - `Google.csv`
   - `TikTok.csv`

## Usage

### Local Development
Run the dashboard locally:
```bash
streamlit run marketing_dashboard.py
```

Or use the deployment helper:
```bash
python deploy.py run
```

The dashboard will open in your browser at `http://localhost:8501`

### Cloud Deployment

#### Option 1: Streamlit Cloud (Recommended)
1. Push your code to a GitHub repository
2. Go to [https://share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Select the repository and branch
5. Set the main file path to `marketing_dashboard.py`
6. Click "Deploy!"

#### Option 2: Other Platforms
- **Heroku**: Use the included `Procfile` and `runtime.txt`
- **Railway**: Deploy directly from GitHub
- **Render**: Connect GitHub repository for automatic deployment

## Data Structure

### Business Data (`business.csv`)
- Daily business metrics including orders, revenue, profit, and customer acquisition

### Marketing Data (`Facebook.csv`, `Google.csv`, `TikTok.csv`)
- Campaign-level data with impressions, clicks, spend, and attributed revenue
- Includes tactic and geographic information

## Dashboard Sections

1. **KPI Cards**: High-level metrics at a glance
2. **Revenue Analysis**: Revenue trends and conversion funnel
3. **Platform Performance**: Comparative analysis across platforms
4. **Tactic Analysis**: Performance by marketing tactic
5. **Detailed Data Tables**: Raw data for further analysis

## Customization

The dashboard supports filtering by:
- Date range
- Platform selection
- Real-time data updates

## Technical Details

- Built with Streamlit for interactive web interface
- Uses Plotly for advanced visualizations
- Pandas for data processing and analysis
- Responsive design with custom CSS styling
