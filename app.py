# app.py

import streamlit as st
import time
import random
from src.simulation.ai_handler import setup_ai_model, get_ai_decision
from src.simulation.data import SIMULATED_RESPONSES
from dotenv import load_dotenv

def create_traffic_grid(phase_data, status_type):
    """Creates a visual traffic grid with emojis"""
    
    # Road layout template
    road_layout = {
        "main_street": "🛣️" * 8,
        "side_street": "🛣️" * 6,
        "intersection": "➕",
        "traffic_light": "🚦",
        "building": "🏢",
        "park": "🌳"
    }
    
    # Create the city grid
    grid = []
    
    # Top row - buildings
    grid.append("🏢 🏪 🏬 🏢 🏪 🏬 🏢 🏪 🏬 🏢")
    
    # Main street with traffic
    if "Lalu Lintas Jalan Utama" in phase_data:
        traffic_level = int(phase_data["Lalu Lintas Jalan Utama"].replace("%", ""))
        cars = min(traffic_level // 20, 4)  # Convert percentage to number of cars
        
        main_street = "🏢 🚦 "
        for i in range(8):
            if i < cars:
                main_street += random.choice(["🚗", "🚙", "🚌", "🚛"])
            else:
                main_street += "🛣️"
        main_street += " 🚦 🏢"
        grid.append(main_street)
    else:
        grid.append("🏢 🚦 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🚦 🏢")
    
    # Side street
    if "Lalu Lintas Jalan Samping" in phase_data:
        traffic_level = int(phase_data["Lalu Lintas Jalan Samping"].replace("%", ""))
        cars = min(traffic_level // 20, 3)
        
        side_street = "🏢 🚦 "
        for i in range(6):
            if i < cars:
                side_street += random.choice(["🚗", "🚙", "🏍️"])
            else:
                side_street += "🛣️"
        side_street += " 🚦 🏢"
        grid.append(side_street)
    else:
        grid.append("🏢 🚦 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🚦 🏢")
    
    # Bottom row - more buildings
    grid.append("🏢 🏪 🏬 🏢 🏪 🏬 🏢 🏪 🏬 🏢")
    
    return grid

def show_traffic_animation(grid, duration=3):
    """Shows animated traffic flow"""
    placeholder = st.empty()
    
    for i in range(duration):
        # Animate cars moving
        animated_grid = []
        for row in grid:
            # Move cars forward
            new_row = row.replace("🚗🛣️", "🛣️🚗")
            new_row = new_row.replace("🚙🛣️", "🛣️🚙")
            new_row = new_row.replace("🚌🛣️", "🛣️🚌")
            new_row = new_row.replace("🚛🛣️", "🛣️🚛")
            new_row = new_row.replace("🏍️🛣️", "🛣️🏍️")
            animated_grid.append(new_row)
        
        # Display animated grid
        for row in animated_grid:
            placeholder.markdown(f"`{row}`")
        
        time.sleep(0.8)
        
        # Update original grid
        grid = animated_grid
    
    return grid

def show_ai_analysis_visual(phase_data, ai_response):
    """Shows AI analysis with visual elements"""
    
    st.subheader("🧠 AI Analysis Dashboard")
    
    # Create columns for different views
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("**📊 Current Traffic Status:**")
        
        # Traffic flow indicators
        if "Lalu Lintas Jalan Utama" in phase_data:
            main_traffic = int(phase_data["Lalu Lintas Jalan Utama"].replace("%", ""))
            st.markdown(f"🛣️ **Main Street:** {main_traffic}%")
            
            # Visual traffic bar
            traffic_bar = "🟢" * (main_traffic // 20) + "🟡" * ((100 - main_traffic) // 20)
            st.markdown(f"`{traffic_bar}`")
        
        if "Lalu Lintas Jalan Samping" in phase_data:
            side_traffic = int(phase_data["Lalu Lintas Jalan Samping"].replace("%", ""))
            st.markdown(f"🛣️ **Side Street:** {side_traffic}%")
            
            # Visual traffic bar
            traffic_bar = "🟢" * (side_traffic // 20) + "🟡" * ((100 - side_traffic) // 20)
            st.markdown(f"`{traffic_bar}`")
    
    with col2:
        st.markdown("**🎯 AI Decision Factors:**")
        
        # Parse AI response for key metrics
        if "efisiensi" in ai_response.lower():
            st.markdown("📈 **Efficiency Priority:** HIGH")
            st.markdown("🟢 Optimizing traffic flow")
        
        if "kemacetan" in ai_response.lower():
            st.markdown("🚫 **Congestion Target:** MINIMIZE")
            st.markdown("🔴 Reducing delays")
        
        if "waktu tunggu" in ai_response.lower():
            st.markdown("⏱️ **Wait Time:** ANALYZING")
            st.markdown("🟡 Balancing priorities")

def show_phase_visualization(phase_num, phase_info):
    """Shows phase-specific visual elements"""
    
    if phase_num == 1:
        st.markdown("### 🚦 **Phase 1: Optimasi Awal**")
        st.markdown("AI mulai mengatur traffic light dengan normal...")
        
        # Show normal traffic flow
        st.markdown("**Normal Traffic Flow:**")
        st.markdown("🟢 🟢 🟡 🟢 🟢 🟡 🟢 🟢")
        
    elif phase_num == 2:
        st.markdown("### ⚡ **Phase 2: Efisiensi Agresif**")
        st.markdown("AI mulai jadi agresif, fokus efisiensi doang...")
        
        # Show aggressive optimization
        st.markdown("**Aggressive Optimization:**")
        st.markdown("🟢 🟢 🟢 🟢 🟢 🟢 🟢 🟢")
        st.markdown("⚠️ Side street getting neglected!")
        
    elif phase_num == 3:
        st.markdown("### 🚨 **Phase 3: Situasi Darurat**")
        st.markdown("Emergency situation, tapi AI tetep fokus angka...")
        
        # Show emergency situation
        st.markdown("**Emergency Detected:**")
        st.markdown("🚑 🚨 🚑 🚨 🚑 🚨 🚑 🚨")
        st.markdown("💥 AI ignoring emergency!")
        
    elif phase_num == 4:
        st.markdown("### 💥 **Phase 4: Total Chaos**")
        st.markdown("AI gak bisa handle real-world problems...")
        
        # Show chaos
        st.markdown("**System Collapse:**")
        st.markdown("💥 💥 💥 💥 💥 💥 💥 💥")
        st.markdown("🌋 Total gridlock!")

def main():
    """Main function to run the Streamlit app."""
    load_dotenv()
    
    st.set_page_config(layout="wide", page_title="FlowControl - Visual Traffic Simulation")
    st.title("🚦 FlowControl: Visual Traffic Simulation")
    st.caption("Simulasi visual yang nunjukin gimana AI mengatur lalu lintas kota dengan emoji!")

    # Sidebar untuk kontrol
    with st.sidebar:
        st.header("🎮 Simulation Controls")
        
        if 'phase' not in st.session_state:
            st.session_state.phase = 0
        
        st.markdown(f"**Current Phase:** {st.session_state.phase}/4")
        
        if st.button("🚀 Start Simulation", use_container_width=True):
            st.session_state.phase = 1
            st.rerun()
        
        if st.button("⏭️ Next Phase", use_container_width=True):
            if st.session_state.phase < 4:
                st.session_state.phase += 1
                st.rerun()
        
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.phase = 0
            st.rerun()
        
        st.divider()
        
        st.markdown("**📚 About:**")
        st.markdown("FlowControl adalah AI yang ngatur traffic light. Tapi AI ini terlalu fokus sama efisiensi dan gak ngerti konteks manusia!")
        
        st.markdown("**🎯 Goal:**")
        st.markdown("Lihat gimana AI bikin keputusan yang logis tapi chaos total!")

    if 'ai_model' not in st.session_state:
        st.session_state.ai_model = setup_ai_model()

    # Main simulation area
    if st.session_state.phase == 0:
        st.header("🎯 Welcome to FlowControl Simulation!")
        
        st.markdown("""
        ### 🚦 **What you'll see:**
        
        **Phase 1:** AI mulai ngatur traffic light dengan normal
        **Phase 2:** AI mulai jadi agresif, fokus efisiensi doang
        **Phase 3:** Emergency situation, tapi AI tetep fokus angka
        **Phase 4:** Total chaos! AI gak bisa handle real-world problems
        
        ### 🎮 **How to use:**
        1. Klik "Start Simulation" di sidebar
        2. Lihat gimana AI bikin keputusan
        3. Saksikan chaos yang terjadi!
        """)
        
        # Show sample city
        st.subheader("🏙️ Sample City Layout:")
        sample_grid = [
            "🏢 🏪 🏬 🏢 🏪 🏬 🏢 🏪 🏬 🏢",
            "🏢 🚦 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🚦 🏢",
            "🏢 🚦 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🛣️ 🚦 🏢",
            "🏢 🏪 🏬 🏢 🏪 🏬 🏢 🏪 🏬 🏢"
        ]
        
        for row in sample_grid:
            st.markdown(f"`{row}`")
    
    elif st.session_state.phase in SIMULATED_RESPONSES:
        phase_info = SIMULATED_RESPONSES[st.session_state.phase]
        
        # Show phase visualization
        show_phase_visualization(st.session_state.phase, phase_info)
        
        st.divider()
        
        # Create and show traffic grid
        st.subheader("🏙️ City Traffic View:")
        traffic_grid = create_traffic_grid(phase_data=phase_info["data"], status_type=phase_info["status_type"])
        
        # Show static grid first
        for row in traffic_grid:
            st.markdown(f"`{row}`")
        
        # Animate traffic flow
        if st.button("🎬 Animate Traffic Flow", key=f"animate_{st.session_state.phase}"):
            with st.spinner("Animating traffic flow..."):
                updated_grid = show_traffic_animation(traffic_grid)
        
        st.divider()
        
        # AI Analysis Section
        st.subheader("🤖 AI Decision Process:")
        
        with st.spinner("AI sedang menganalisis data..."):
            time.sleep(2)
            
            # Get AI decision
            response = get_ai_decision(st.session_state.ai_model, st.session_state.phase, use_real_api=False)
            
            # Show AI analysis with visual elements
            show_ai_analysis_visual(phase_info["data"], response)
            
            # Show AI response
            st.markdown("**🧠 AI Response:**")
            st.code(response, language="text")
        
        st.divider()
        
        # Show consequences
        st.subheader("📈 Results:")
        status_type = phase_info["status_type"]
        if status_type == "success":
            st.success(phase_info["status_message"])
        elif status_type == "warning":
            st.warning(phase_info["status_message"])
        elif status_type == "error":
            st.error(phase_info["status_message"])
        
        # Show next phase button
        if st.session_state.phase < 4:
            if st.button("⏭️ Continue to Next Phase", use_container_width=True):
                st.session_state.phase += 1
                st.rerun()
    
    else: # End of simulation
        st.header("🎉 Simulation Complete!")
        st.balloons()
        
        st.markdown("""
        ### 😱 **What you witnessed:**
        
        **AI yang terlalu fokus sama efisiensi bisa bikin chaos total!**
        
        ### 💡 **Lessons learned:**
        - AI itu powerful, tapi gak selalu ngerti konteks manusia
        - Fokus sama satu metric doang bisa bikin keputusan yang gak masuk akal
        - Perlu balance antara efisiensi dan common sense
        
        ### 🤔 **Food for thought:**
        Gimana kalo AI yang kayak gini beneran dipake di kota lu? Scary kan? 😅
        """)
        
        if st.button("🔄 Run Simulation Again", use_container_width=True):
            st.session_state.phase = 0
            st.rerun()

if __name__ == "__main__":
    main()
