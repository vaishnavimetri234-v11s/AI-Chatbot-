"""
MAIN APP - Streamlit Interface
===============================

PURPOSE: 
- Create the web interface users see
- Integrate all modules together (NLP, Analytics, Visualization)
- Manage the complete flow from user input to displayed results

HOW IT WORKS:
1. User sees a clean web interface
2. User types a query in the text box
3. User clicks "Analyze" button
4. System processes: NLP → Analytics → Visualization
5. Results display on screen

WHY STREAMLIT:
- Easy to build web interfaces with Python
- No need for HTML/CSS/JavaScript knowledge
- Works great with data analysis and visualization
- Perfect for prototyping and demos
"""

import streamlit as st

# Import our custom modules
from SIMPLE_nlp_module import process_query, validate_structure
from SIMPLE_analytics_module import analyze_data, validate_analytics_output
from SIMPLE_visualization_module import create_visualization, validate_visualization


# ============================================================
# SECTION 1: PAGE CONFIGURATION
# ============================================================
# Configure how the Streamlit page looks

st.set_page_config(
    page_title="Chatbot Interface",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# SECTION 2: HEADER AND TITLE
# ============================================================
# Display the main title and description

st.markdown("# 🤖 AI Chatbot - Data Analysis Interface")
st.markdown("### Simple Prototype - Team 5")
st.write("Ask questions about company data and get instant analysis with charts.")
st.divider()


# ============================================================
# SECTION 3: SIDEBAR - SYSTEM INFO
# ============================================================
# Add information in the sidebar (left panel)

with st.sidebar:
    st.markdown("### 📋 How It Works")
    st.write("""
    1. **You type** a natural language question
    2. **NLP Module** understands what you want
    3. **Analytics Module** analyzes the data
    4. **Visualization Module** creates a chart
    5. **Results** display automatically
    """)
    
    st.markdown("### 📝 Example Queries")
    st.code("Show top 5 products by revenue", language="text")
    st.code("Compare profit by region", language="text")
    st.code("Which products have highest sales", language="text")
    
    st.markdown("### ⚙️ System Status")
    st.success("✅ NLP Module Ready")
    st.success("✅ Analytics Module Ready")
    st.success("✅ Visualization Module Ready")


# ============================================================
# SECTION 4: USER INPUT AREA
# ============================================================
# Create where user types their query

st.markdown("### 🔍 Enter Your Query")

# Create two columns for input
col1, col2 = st.columns([3, 1])

with col1:
    # Text input for user query
    user_query = st.text_input(
        "What would you like to analyze?",
        placeholder="Example: Show top 5 products by revenue",
        label_visibility="collapsed"
    )

with col2:
    # Submit button
    submit_button = st.button("🚀 Analyze", use_container_width=True)

st.divider()


# ============================================================
# SECTION 5: PROCESS AND DISPLAY RESULTS
# ============================================================
# This section runs when user clicks the button

if submit_button and user_query.strip():
    # User clicked button AND entered something
    
    st.markdown("### 📊 Processing Your Query...")
    
    # Create a progress section
    progress_placeholder = st.empty()
    status_placeholder = st.empty()
    
    try:
        # ====================================================
        # PHASE 1: NLP PROCESSING
        # ====================================================
        status_placeholder.text("⏳ Phase 1/4: NLP Processing...")
        progress_placeholder.progress(25)
        
        # Call NLP module to understand the query
        nlp_output = process_query(user_query)
        
        # Validate that NLP output is correct
        if not validate_structure(nlp_output):
            st.error("❌ NLP Processing failed - Invalid output")
            st.stop()
        
        status_placeholder.text("✅ Phase 1 Complete: NLP understood your query")
        
        
        # ====================================================
        # PHASE 2: ANALYTICS PROCESSING
        # ====================================================
        status_placeholder.text("⏳ Phase 2/4: Analytics Processing...")
        progress_placeholder.progress(50)
        
        # Call Analytics module to analyze data
        analytics_output = analyze_data(nlp_output)
        
        # Validate that analytics output is correct
        if not validate_analytics_output(analytics_output):
            st.error("❌ Analytics Processing failed - No data found")
            st.stop()
        
        status_placeholder.text("✅ Phase 2 Complete: Data analyzed")
        
        
        # ====================================================
        # PHASE 3: VISUALIZATION
        # ====================================================
        status_placeholder.text("⏳ Phase 3/4: Creating Visualization...")
        progress_placeholder.progress(75)
        
        # Call Visualization module to create chart
        chart_figure = create_visualization(analytics_output)
        
        # Validate that chart was created
        if not validate_visualization(chart_figure):
            st.error("❌ Visualization failed")
            st.stop()
        
        status_placeholder.text("✅ Phase 3 Complete: Chart created")
        
        
        # ====================================================
        # PHASE 4: DISPLAY RESULTS
        # ====================================================
        status_placeholder.text("⏳ Phase 4/4: Displaying Results...")
        progress_placeholder.progress(100)
        
        status_placeholder.text("✅ All phases complete!")
        
    except Exception as e:
        # If anything goes wrong, show error message
        st.error(f"❌ Error: {str(e)}")
        st.stop()
    
    
    # ====================================================
    # DISPLAY RESULTS IN TABS
    # ====================================================
    # Organize results in multiple tabs for clarity
    
    st.divider()
    st.markdown("### ✅ Results")
     
    
    # Create three tabs
    tab1, tab2, tab3 = st.tabs(["📊 Chart", "📋 Data", "📝 Summary"])
    
    with tab1:
        # Tab 1: Show the chart
        st.markdown("#### Visualization")
        st.pyplot(chart_figure)
    
    with tab2:
        # Tab 2: Show the data table
        st.markdown("#### Analyzed Data")
        st.dataframe(analytics_output['data'], use_container_width=True)
        
        # Add download button for CSV
        csv_data = analytics_output['data'].to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv_data,
            file_name="analysis_results.csv",
            mime="text/csv"
        )
    
    with tab3:
        # Tab 3: Show the summary text
        st.markdown("#### Analysis Summary")
        st.info(analytics_output['summary'])
    
    
    # ====================================================
    # SHOW NLP PROCESSING DETAILS (FOR LEARNING)
    # ====================================================
    with st.expander("🔍 View NLP Processing Details"):
        st.markdown("**NLP Module Output:**")
        st.json(nlp_output)
        st.markdown("""
        This shows what the NLP module understood:
        - **intent**: Type of analysis (ranking, comparison, trend)
        - **metric**: What to measure (revenue, profit, sales)
        - **entity**: What to group by (product, region)
        - **limit**: How many results to show
        """)


# ============================================================
# SECTION 6: FOOTER
# ============================================================
# Add footer information

st.divider()
