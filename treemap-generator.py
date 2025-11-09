#!/usr/bin/env python3
"""
Treemap Generator
Creates treemap visualizations from CSV data files.

Usage:
    uv run create_treemap.py <csv_file> <title> [options]

Examples:
    uv run create_treemap.py data.csv "My Treemap" --label-col Technology --value-col Total
    uv run create_treemap.py data.csv "Sales Data" -l Product -v Sales -o sales_map
"""

import argparse
import sys
import pandas as pd
import plotly.express as px
from pathlib import Path


def create_treemap(csv_file, title, label_col='Item', value_col='Value', output_prefix='treemap', value_prefix=None):
    """
    Create a treemap from CSV data.
    
    Args:
        csv_file: Path to CSV file
        title: Title for the treemap
        label_col: Column name for labels (default: 'Item')
        value_col: Column name for values (default: 'Value')
        output_prefix: Prefix for output files (default: 'treemap')
        value_prefix: Optional prefix for values (e.g., '$' for money)
    """
    try:
        # Read CSV file
        df = pd.read_csv(csv_file)
        
        # Validate columns exist
        if label_col not in df.columns:
            print(f"Error: Column '{label_col}' not found in CSV file.")
            print(f"Available columns: {', '.join(df.columns)}")
            sys.exit(1)
            
        if value_col not in df.columns:
            print(f"Error: Column '{value_col}' not found in CSV file.")
            print(f"Available columns: {', '.join(df.columns)}")
            sys.exit(1)
        
        # Create treemap
        fig = px.treemap(
            df,
            path=[label_col],
            values=value_col,
            title=title,
            custom_data=[value_col]
        )
        
        # Update traces to show custom labels with name and value
        if value_prefix:
            text_template = f'<b>%{{label}}</b><br>{value_prefix}%{{customdata[0]:,}}'
        else:
            text_template = '<b>%{label}</b><br>%{customdata[0]:,}'
        
        fig.update_traces(
            texttemplate=text_template,
            textposition='middle center'
        )
        
        # Generate output file paths
        png_file = f'{output_prefix}.png'
        svg_file = f'{output_prefix}.svg'
        
        # Save as PNG and SVG
        print(f"Generating treemap from {csv_file}...")
        fig.write_image(png_file)
        fig.write_image(svg_file, format='svg')
        
        print(f"✓ Created: {png_file}")
        print(f"✓ Created: {svg_file}")
        
    except FileNotFoundError:
        print(f"Error: CSV file '{csv_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Create treemap visualizations from CSV data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s all-tech-spent-totals.csv "Technology Spending"
  %(prog)s data.csv "Sales by Region" -l Region -v Revenue -o regional_sales
  %(prog)s staff.csv "Staff Spending" --label-col Name --value-col Amount
        """
    )
    
    parser.add_argument('csv_file', help='Path to CSV file')
    parser.add_argument('title', help='Title for the treemap')
    parser.add_argument('-l', '--label-col', default='Item',
                       help='Column name for labels (default: Item)')
    parser.add_argument('-v', '--value-col', default='Total',
                       help='Column name for values (default: Value)')
    parser.add_argument('-o', '--output', default='treemap',
                       help='Output file prefix (default: treemap)')
    parser.add_argument('-p', '--prefix', default=None,
                       help='Optional prefix for values (e.g., "$" for money)')
    
    args = parser.parse_args()
    
    create_treemap(
        csv_file=args.csv_file,
        title=args.title,
        label_col=args.label_col,
        value_col=args.value_col,
        output_prefix=args.output,
        value_prefix=args.prefix
    )


if __name__ == '__main__':
    main()
