#!/usr/bin/env python3
"""
Test script to validate the notebook functionality
"""

import pandas as pd
import numpy as np
import os
import sys

def test_data_loading():
    """Test if data files can be loaded correctly"""
    print("Testing data loading...")
    
    try:
        # Test Fear & Greed Index loading
        fear_greed_df = pd.read_csv('csv_files/fear_greed_index.csv')
        print(f"✓ Fear & Greed Index loaded: {fear_greed_df.shape}")
        
        # Test Historical Data loading
        historical_data_df = pd.read_csv('csv_files/historical_data.csv')
        print(f"✓ Historical Data loaded: {historical_data_df.shape}")
        
        return True
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_data_preprocessing():
    """Test basic data preprocessing"""
    print("\nTesting data preprocessing...")
    
    try:
        # Load data
        fear_greed_df = pd.read_csv('csv_files/fear_greed_index.csv')
        historical_data_df = pd.read_csv('csv_files/historical_data.csv')
        
        # Test date conversion
        fear_greed_df['date'] = pd.to_datetime(fear_greed_df['date'])
        historical_data_df['Timestamp IST'] = pd.to_datetime(historical_data_df['Timestamp IST'], format='%d-%m-%Y %H:%M')
        
        print("✓ Date conversion successful")
        
        # Test sentiment categorization
        def categorize_sentiment(value):
            if value <= 25:
                return 'Extreme Fear'
            elif value <= 45:
                return 'Fear'
            elif value <= 55:
                return 'Neutral'
            elif value <= 75:
                return 'Greed'
            else:
                return 'Extreme Greed'
        
        fear_greed_df['sentiment_category'] = fear_greed_df['value'].apply(categorize_sentiment)
        print("✓ Sentiment categorization successful")
        
        return True
    except Exception as e:
        print(f"✗ Data preprocessing failed: {e}")
        return False

def test_analysis_functions():
    """Test basic analysis functions"""
    print("\nTesting analysis functions...")
    
    try:
        # Load and preprocess data
        fear_greed_df = pd.read_csv('csv_files/fear_greed_index.csv')
        historical_data_df = pd.read_csv('csv_files/historical_data.csv')
        
        fear_greed_df['date'] = pd.to_datetime(fear_greed_df['date'])
        historical_data_df['Timestamp IST'] = pd.to_datetime(historical_data_df['Timestamp IST'], format='%d-%m-%Y %H:%M')
        historical_data_df['date'] = historical_data_df['Timestamp IST'].dt.date
        historical_data_df['date'] = pd.to_datetime(historical_data_df['date'])
        
        # Test merging
        merged_df = historical_data_df.merge(fear_greed_df, on='date', how='left')
        print(f"✓ Data merging successful: {merged_df.shape}")
        
        # Test basic aggregations
        # First add sentiment category to merged data
        def categorize_sentiment(value):
            if pd.isna(value):
                return 'Unknown'
            if value <= 25:
                return 'Extreme Fear'
            elif value <= 45:
                return 'Fear'
            elif value <= 55:
                return 'Neutral'
            elif value <= 75:
                return 'Greed'
            else:
                return 'Extreme Greed'
        
        merged_df['sentiment_category'] = merged_df['value'].apply(categorize_sentiment)
        sentiment_analysis = merged_df.groupby('sentiment_category').agg({
            'Closed PnL': ['count', 'mean', 'sum']
        })
        print("✓ Basic aggregations successful")
        
        return True
    except Exception as e:
        print(f"✗ Analysis functions failed: {e}")
        return False

def test_output_directory():
    """Test if output directory is writable"""
    print("\nTesting output directory...")
    
    try:
        # Create a test file
        test_file = 'outputs/test_output.txt'
        with open(test_file, 'w') as f:
            f.write("Test output file")
        
        # Check if file was created
        if os.path.exists(test_file):
            print("✓ Output directory is writable")
            os.remove(test_file)  # Clean up
            return True
        else:
            print("✗ Output directory test failed")
            return False
    except Exception as e:
        print(f"✗ Output directory test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("NOTEBOOK FUNCTIONALITY TEST")
    print("=" * 50)
    
    tests = [
        test_data_loading,
        test_data_preprocessing,
        test_analysis_functions,
        test_output_directory
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Notebook is ready to use.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
