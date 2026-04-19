"""
NLP MODULE - Simple Natural Language Processing
==============================================

PURPOSE: Convert user's natural language query into structured format
EXAMPLE: "Show top 5 products by revenue" → {"intent": "ranking", "metric": "revenue", ...}

HOW IT WORKS:
1. User types a question in natural language (human words)
2. This module reads those words
3. Finds key information (what they want, what metric, etc.)
4. Converts to structured JSON format
5. Passes to Analytics module

WHY THIS MATTERS:
- Other modules need STRUCTURED data (JSON), not plain text
- This module bridges the gap between human language and machine language
"""

import json


def process_query(user_input):
    """
    WHAT THIS DOES:
    Takes raw user question and extracts key information
    
    INPUT EXAMPLE:
    user_input = "Show top 5 products by revenue"
    
    OUTPUT EXAMPLE:
    {
        "intent": "ranking",
        "metric": "revenue",
        "entity": "product",
        "year": 2023,
        "limit": 5
    }
    
    HOW TO USE:
    from nlp_module import process_query
    result = process_query("Show top 5 products by revenue")
    """
    
    # Convert to lowercase for easier matching
    query_lower = user_input.lower()
    
    # ============================================
    # STEP 1: DETECT INTENT (What type of analysis)
    # ============================================
    # Intent = What does user want to DO?
    # Examples: ranking (top 5), comparison (vs), trend (over time)
    
    if 'top' in query_lower or 'highest' in query_lower or 'best' in query_lower:
        intent = "ranking"
        # User wants to see TOP items
    elif 'vs' in query_lower or 'compare' in query_lower or 'between' in query_lower:
        intent = "comparison"
        # User wants to COMPARE items
    elif 'trend' in query_lower or 'over time' in query_lower or 'growth' in query_lower:
        intent = "trend"
        # User wants to see TRENDS
    else:
        intent = "ranking"  # Default fallback
    
    
    # ============================================
    # STEP 2: DETECT METRIC (What to measure)
    # ============================================
    # Metric = What number/value should we analyze?
    # Examples: revenue, sales, profit
    
    if 'revenue' in query_lower:
        metric = "revenue"
    elif 'sales' in query_lower:
        metric = "sales"
    elif 'profit' in query_lower:
        metric = "profit"
    else:
        metric = "revenue"  # Default fallback
    
    
    # ============================================
    # STEP 3: DETECT ENTITY (What to group by)
    # ============================================
    # Entity = What category/dimension?
    # Examples: product, region, month
    
    if 'product' in query_lower:
        entity = "product"
    elif 'region' in query_lower:
        entity = "region"
    elif 'month' in query_lower or 'monthly' in query_lower:
        entity = "month"
    else:
        entity = "product"  # Default fallback
    
    
    # ============================================
    # STEP 4: SET DEFAULT VALUES
    # ============================================
    year = 2023  # Analysis year
    limit = 5    # How many items to show
    
    
    # ============================================
    # STEP 5: CREATE STRUCTURED OUTPUT
    # ============================================
    # This is the structured format other modules expect
    
    structured_output = {
        "intent": intent,           # What type of analysis
        "metric": metric,           # What to measure
        "entity": entity,           # What to group by
        "year": year,               # Time period
        "limit": limit,             # Number of results
        "raw_query": user_input     # Original user input (for reference)
    }
    
    return structured_output


def validate_structure(nlp_output):
    """
    WHAT THIS DOES:
    Checks if NLP output has all required fields
    Makes sure nothing is missing
    
    INPUT:
    nlp_output = {"intent": "ranking", "metric": "revenue", ...}
    
    OUTPUT:
    True if all required fields exist
    False if something is missing
    
    WHY IT MATTERS:
    If a field is missing, the Analytics module will fail
    This validation catches problems EARLY before they crash the system
    """
    
    # List of fields that MUST exist
    required_fields = ["intent", "metric", "entity", "year", "limit"]
    
    # Check if each required field exists in the output
    for field in required_fields:
        if field not in nlp_output:
            # If any field is missing, return False
            return False
    
    # If all fields exist, return True
    return True


# ============================================================
# LEARNING SECTION - HOW TO EXPLAIN THIS TO YOUR TEAM
# ============================================================

"""
HOW TO EXPLAIN NLP MODULE:

1. SIMPLE EXPLANATION:
   "The NLP module takes what the user types and converts it to 
    a format other modules can understand. Like translating English 
    to a language computers understand."

2. TECHNICAL EXPLANATION:
   "It uses keyword detection to identify:
    - Intent: What type of analysis (ranking, comparison, trend)
    - Metric: What to measure (revenue, sales, profit)
    - Entity: What to group by (product, region, month)
    
    Then it creates a JSON object with this structured data."

3. WHY IT MATTERS:
   "Without this module, we'd have raw text. With it, we have 
    structured data that Analytics and Visualization can process."

4. HOW IT WORKS (Step by Step):
   Step 1: Read user input
   Step 2: Find keywords
   Step 3: Match keywords to intent/metric/entity
   Step 4: Create JSON structure
   Step 5: Return structured data

5. EXAMPLE TO SHOW:
   Input:  "Show top 5 products by revenue"
   Output: {
             "intent": "ranking",
             "metric": "revenue",
             "entity": "product",
             "year": 2023,
             "limit": 5
           }
"""