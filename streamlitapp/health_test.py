import streamlit as st
import requests
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Health Check Dashboard",
    page_icon="🏥",
    layout="wide"
)

# Title and description
st.title("🏥 Health Check Dashboard")
st.markdown("Monitor the health status of your FastAPI server")

# Sidebar configuration
st.sidebar.header("Configuration")
api_url = st.sidebar.text_input(
    "API URL",
    value="http://localhost:8000",
    help="Enter the base URL of your FastAPI server"
)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("Health Check")
    
    if st.button("Check Health Status", type="primary", use_container_width=True):
        try:
            with st.spinner("Checking server health..."):
                response = requests.get(f"{api_url}/health", timeout=5)
                
            if response.status_code == 200:
                data = response.json()
                st.success("✅ Server is healthy!")
                
                # Display health information
                st.json(data)
                
                # Display metrics
                st.metric("Status Code", response.status_code)
                st.metric("Response Time", f"{response.elapsed.total_seconds():.3f}s")
                
            else:
                st.error(f"❌ Server returned status code: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            st.error("❌ Connection Error: Could not connect to the server")
            st.info("💡 Make sure the FastAPI server is running on the specified URL")
        except requests.exceptions.Timeout:
            st.error("❌ Timeout: Server did not respond in time")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

with col2:
    st.subheader("Server Information")
    
    if st.button("Get Root Info", use_container_width=True):
        try:
            with st.spinner("Fetching server info..."):
                response = requests.get(f"{api_url}/", timeout=5)
                
            if response.status_code == 200:
                data = response.json()
                st.success("✅ Server is reachable!")
                st.json(data)
            else:
                st.error(f"❌ Status code: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            st.error("❌ Connection Error: Could not connect to the server")
        except requests.exceptions.Timeout:
            st.error("❌ Timeout: Server did not respond in time")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown(f"**Last checked:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Instructions in sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("Instructions")
st.sidebar.markdown("""
1. Start your FastAPI server:
   ```
   cd app
   python main.py
   ```
   Or use uvicorn:
   ```
   uvicorn app.main:app --reload
   ```

2. Click the buttons to check server health

3. Adjust the API URL if needed
""")
