import pandas as pd

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


def create_visualization(analytics_output):
    if plt is None:
        raise ImportError(
            "Missing dependency: matplotlib. Install it with "
            "python -m pip install matplotlib or "
            "python -m pip install -r SIMPLE_requirements.txt."
        )

    df = analytics_output['data']
    chart_type = analytics_output['chart_type']
    metric = analytics_output['metric']
    entity = analytics_output['entity']

    x_column = df.columns[0]
    y_column = df.columns[1]

    fig, ax = plt.subplots(figsize=(10, 6))

    if chart_type == "bar":
        bars = ax.bar(
            df[x_column],
            df[y_column],
            color='steelblue',
            edgecolor='black',
            linewidth=1.2
        )

        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f'${height:,.0f}',
                ha='center',
                va='bottom',
                fontweight='bold',
                fontsize=10
            )

        ax.set_ylabel(y_column, fontsize=12, fontweight='bold')
        ax.set_xlabel(x_column, fontsize=12, fontweight='bold')
        ax.set_title(f'{y_column} by {x_column}', fontsize=14, fontweight='bold')
    
    
    elif chart_type == "line":
        ax.plot(
            df[x_column],
            df[y_column],
            marker='o',
            linewidth=2.5,
            markersize=8,
            color='#1f77b4'
        )
        
        ax.grid(True, alpha=0.3)
        
        for i, row in df.iterrows():
            ax.text(
                i,
                row[y_column],
                f'${row[y_column]:,.0f}',
                ha='center',
                va='bottom',
                fontweight='bold',
                fontsize=9
            )

        ax.set_ylabel(y_column, fontsize=12, fontweight='bold')
        ax.set_xlabel(x_column, fontsize=12, fontweight='bold')
        ax.set_title(f'{y_column} Trend', fontsize=14, fontweight='bold')
    
    
    elif chart_type == "pie":
        wedges, texts, autotexts = ax.pie(
            df[y_column],
            labels=df[x_column],
            autopct='%1.1f%%',
            startangle=90
        )
        
        for text in texts:
            text.set_fontsize(10)
            text.set_fontweight('bold')
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title(f'{y_column} Distribution', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig


def validate_visualization(fig):
    if fig is None:
        return False
    
    if not hasattr(fig, 'axes'):
        return False
    
    return True