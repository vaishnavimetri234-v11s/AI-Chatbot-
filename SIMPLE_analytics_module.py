import pandas as pd


def get_sample_data():
    data = {
        'Product': ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Headphones'],
        'Region': ['North', 'East', 'South', 'West', 'Central'],
        'Revenue': [45000, 35000, 12000, 8000, 22000],
        'Profit': [13500, 10500, 3600, 2400, 6600],
        'Sales': [150, 280, 300, 400, 200]
    }
    return pd.DataFrame(data)


def analyze_data(nlp_structure):
    df = get_sample_data()

    intent = nlp_structure['intent']
    metric = nlp_structure['metric']
    entity = nlp_structure['entity']
    limit = nlp_structure['limit']

    metric_column_map = {
        'revenue': 'Revenue',
        'profit': 'Profit',
        'sales': 'Sales'
    }
    metric_column = metric_column_map.get(metric, 'Revenue')
    
    entity_column_map = {
        'product': 'Product',
        'region': 'Region'
    }
    entity_column = entity_column_map.get(entity, 'Product')

    grouped_data = df.groupby(entity_column)[metric_column].sum()
    grouped_data = grouped_data.sort_values(ascending=False)
    grouped_data = grouped_data.head(limit)

    result_df = pd.DataFrame({
        entity_column: grouped_data.index,
        metric_column: grouped_data.values
    })

    if intent == "ranking":
        chart_type = "bar"
    elif intent == "comparison":
        chart_type = "bar"
    elif intent == "trend":
        chart_type = "line"
    else:
        chart_type = "bar"

    total_value = grouped_data.sum()
    top_entity = grouped_data.index[0]
    top_value = grouped_data.values[0]
    
    summary = f"""
    Analysis Results: Top {limit} {entity_column}s by {metric_column}
    
    Total {metric_column}: ${total_value:,.2f}
    Number of {entity_column}s: {len(grouped_data)}
    Top {entity_column}: {top_entity}
    Top Value: ${top_value:,.2f}
    
    This analysis shows the top performing {entity_column}s 
    based on {metric_column} metric.
    """

    analytics_output = {
        'data': result_df,
        'summary': summary.strip(),
        'chart_type': chart_type,
        'intent': intent,
        'metric': metric_column,
        'entity': entity_column
    }
    
    return analytics_output


def validate_analytics_output(analytics_data):
    required_fields = ['data', 'summary', 'chart_type']
    for field in required_fields:
        if field not in analytics_data:
            return False

    if analytics_data['data'].empty:
        return False
    
    return True
