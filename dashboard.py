import streamlit as st
import plotly.express as px
from numpy import random
import numpy as np
import pandas as pd
from PIL import Image
import os

df = pd.read_csv(r"dataset.csv")

def safe_read_csv(path):
    try:
        return pd.read_csv(path)
    except Exception:
        return None

medicine_inventory = safe_read_csv(r"medicine_inventory.csv")
blood_inventory = safe_read_csv(r"blood_inventory.csv")
bed_inventory = safe_read_csv(r"bed_inventory.csv")
staff_inventory = safe_read_csv(r"staff_inventory.csv")
equipment_inventory = safe_read_csv(r"equipment_inventory.csv")

st.set_page_config(
    page_title='Hospital Management',
    page_icon='🌟',
    layout='wide'
)

if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Overview'

st.markdown("""
    <style>
        .nav-button {
            padding: 10px 20px;
            margin: 5px;
            border-radius: 5px;
            border: none;
            cursor: pointer;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='margin-top: -10px;'>Hospital Management Dashboard 📊</h1>", unsafe_allow_html=True)

col_nav1, col_nav2, col_nav3, col_nav4, col_nav5 = st.columns(5)

with col_nav1:
    if st.button("📊 Overview", key="btn_overview", use_container_width=True):
        st.session_state.current_page = 'Overview'

with col_nav2:
    if st.button("🔍 Disease Analysis", key="btn_disease", use_container_width=True):
        st.session_state.current_page = 'Disease Analysis'

with col_nav3:
    if st.button("📈 Statistics", key="btn_stats", use_container_width=True):
        st.session_state.current_page = 'Statistics'

with col_nav4:
    if st.button("📋 Visualizations", key="btn_viz", use_container_width=True):
        st.session_state.current_page = 'Visualizations'

with col_nav5:
    if st.button("💊 Inventory", key="btn_inventory", use_container_width=True):
        st.session_state.current_page = 'Inventory'

st.markdown("<hr style='border: 2px solid #ccc;'>", unsafe_allow_html=True)

total_patients = 500
discharged_count = df.loc[df['Status_Info'] == 'Discharged'].count()[0]
died_count = df.loc[df['Status_Info'] == 'Died'].count()[0]
yes_count = df['Positive_Review'].value_counts().get('Yes', 0)
total_reviews = df['Positive_Review'].count()
positive_percentage = (yes_count / total_reviews) * 100
Emergency_count = df.loc[df['Type_Of_Admission'] == 'Emergency'].count()[0]

if st.session_state.current_page == 'Overview':
    st.markdown("<h2>📊 Overview</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0.5px solid #ccc;'>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Discharged 🛏️", value=discharged_count, delta=10, delta_color="normal")
        st.metric(label="No Of Patients Died ❌", value=died_count, delta=2, delta_color="inverse")
        
    with col2:
        st.metric(label="Positve Reviews ✅", value=f"{positive_percentage:.2f}%", delta=1.5, delta_color="normal")
        st.metric(label="Revenue 💵", value=15324, delta=5000, delta_color="normal")

    with col3:
        st.metric(label="Avg Waiting Time ⌛", value=20, delta=-5.6, delta_color="normal")
        st.metric(label="Emergency Cases ⚠️", value=Emergency_count, delta=-8, delta_color="inverse")

    st.markdown("<hr style='border: 2px solid #ccc;'>", unsafe_allow_html=True)
    
    st.markdown("<h3>Quick Stats</h3>", unsafe_allow_html=True)
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.info(f"**Total Patients**: {total_patients}")
    with stat_col2:
        st.success(f"**Discharged**: {discharged_count}")
    with stat_col3:
        st.warning(f"**Under Treatment**: {df.loc[df['Status_Info'] == 'Admitted'].count()[0]}")
    with stat_col4:
        st.error(f"**Deaths**: {died_count}")

elif st.session_state.current_page == 'Disease Analysis':
    st.markdown("<h2>🔍 Disease Analysis</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0.5px solid #ccc;'>", unsafe_allow_html=True)
    
    disease_filter = st.selectbox("Select a Disease to Analyze", df["D_name"].unique())
    
    if (disease_filter == 'Diabetes'):
        filtered_df = df.query("D_name == 'Diabetes'")
    elif (disease_filter == 'cardio arrest'):
        filtered_df = df.query("D_name == 'cardio arrest'")
    elif (disease_filter == 'respiratory problems'):
        filtered_df = df.query("D_name == 'respiratory problems'")
    elif (disease_filter == 'Covid'):
        filtered_df = df.query("D_name == 'Covid'")
    elif (disease_filter == 'Hypertension'):
        filtered_df = df.query("D_name == 'Hypertension'")
    elif (disease_filter == 'TB'):
        filtered_df = df.query("D_name == 'TB'")
    elif (disease_filter == 'Cancer'):
        filtered_df = df.query("D_name == 'Cancer'")
    elif (disease_filter == 'Infant_and_Pregnancy cases'):
        filtered_df = df.query("D_name == 'Infant_and_Pregnancy cases'")
    elif (disease_filter == 'accident_cases'):
        filtered_df = df.query("D_name == 'accident_cases'")
    else:
        filtered_df = df
    
    st.markdown(f"<h3>Analysis for {disease_filter}</h3>", unsafe_allow_html=True)
    
    fig1, fig2, fig3 = st.columns(3) 
    with fig1:
        if filtered_df is not None:
            st.subheader('Gender Distribution')
            gender_counts = filtered_df['Gender'].value_counts()
            st.bar_chart(gender_counts)

    with fig2:
        if filtered_df is not None:
            st.subheader('By Location & Gender')
            location_gender = pd.crosstab(filtered_df["Location"], df['Gender'])
            st.bar_chart(location_gender)
            
    with fig3:
        if filtered_df is not None:
            st.subheader('Location & Disease Distribution')
            local_disease = pd.crosstab(filtered_df['Location'], filtered_df['D_name'])
            st.area_chart(local_disease) 
    
    st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
    
    figu1, figu2 = st.columns(2)
    with figu1:
        status_info_counts = filtered_df['Status_Info'].value_counts()
        fig_status_info_pie = px.pie(values=status_info_counts, names=status_info_counts.index)
        st.subheader('Status Distribution')
        st.plotly_chart(fig_status_info_pie, use_container_width=True)
        
    with figu2:
        blood_gender = pd.crosstab(filtered_df['Blood_Type'], filtered_df['Gender'])
        fig_blood_gender = px.bar(blood_gender, barmode='group')
        st.subheader('Blood Type by Gender')
        st.plotly_chart(fig_blood_gender, use_container_width=True)

elif st.session_state.current_page == 'Statistics':
    st.markdown("<h2>📈 Overall Statistics</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0.5px solid #ccc;'>", unsafe_allow_html=True)
    
    stats_col1, stats_col2 = st.columns(2)
    
    with stats_col1:
        st.subheader('Disease Distribution by Gender')
        disease_gender = pd.crosstab(df['D_name'], df['Gender'])
        st.bar_chart(disease_gender)
    
    with stats_col2:
        st.subheader('Blood Type Distribution')
        blood_gender = pd.crosstab(df['Blood_Type'], df['Gender'])
        st.bar_chart(blood_gender)
    
    st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
    
    stats_col3, stats_col4 = st.columns(2)
    
    with stats_col3:
        st.subheader('Patients by Location')
        st.bar_chart(df['Location'].value_counts())
    
    with stats_col4:
        st.subheader('Patients by Addiction Status')
        st.bar_chart(df['Addiction'].value_counts())
    
    st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
    
    stats_col5, stats_col6 = st.columns(2)
    
    with stats_col5:
        st.subheader('Addiction Distribution by Gender')
        addiction_gender = pd.crosstab(df['Addiction'], df['Gender'])
        st.bar_chart(addiction_gender)
    
    with stats_col6:
        st.subheader('Patient Status Distribution')
        status_info_counts = df['Status_Info'].value_counts()
        st.bar_chart(status_info_counts)

elif st.session_state.current_page == 'Visualizations':
    st.markdown("<h2>📋 Advanced Visualizations</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0.5px solid #ccc;'>", unsafe_allow_html=True)
    
    visualization_option = st.selectbox('Select Visualization', 
        ('Disease Distribution by Gender',
         'Blood Distribution By Gender', 
         'Location Count',
         'Addiction Count',
         'Addiction vs. Gender',
         'Status Info Counts',
         'Type of Admission Counts'))

    if visualization_option == 'Disease Distribution by Gender':
        st.subheader('Disease Distribution by Gender')
        disease_gender = pd.crosstab(df['D_name'], df['Gender'])
        fig = px.bar(disease_gender, barmode='group', title='Disease Distribution by Gender')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Blood Distribution By Gender':
        st.subheader('Blood Distribution By Gender')
        blood_gender = pd.crosstab(df['Blood_Type'], df['Gender'])
        fig = px.bar(blood_gender, barmode='group', title='Blood Type Distribution by Gender')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Location Count':
        st.subheader('Count of Patients by Location')
        fig = px.pie(values=df['Location'].value_counts(), names=df['Location'].value_counts().index, title='Patient Distribution by Location')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Addiction Count':
        st.subheader('Count of Patients by Addiction Status')
        fig = px.pie(values=df['Addiction'].value_counts(), names=df['Addiction'].value_counts().index, title='Patient Distribution by Addiction')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Addiction vs. Gender':
        st.subheader('Addiction Distribution by Gender')
        addiction_gender = pd.crosstab(df['Addiction'], df['Gender'])
        fig = px.bar(addiction_gender, barmode='group', title='Addiction Distribution by Gender')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Status Info Counts':
        st.subheader('Patient Status Distribution')
        fig = px.pie(values=df['Status_Info'].value_counts(), names=df['Status_Info'].value_counts().index, title='Patient Status Distribution')
        st.plotly_chart(fig, use_container_width=True)

    elif visualization_option == 'Type of Admission Counts':
        st.subheader('Admission Type Distribution')
        fig = px.pie(values=df['Type_Of_Admission'].value_counts(), names=df['Type_Of_Admission'].value_counts().index, title='Admission Type Distribution')
        st.plotly_chart(fig, use_container_width=True)

elif st.session_state.current_page == 'Inventory':
    st.markdown("<h2>💊 Hospital Inventory Management</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0.5px solid #ccc;'>", unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📦 Medicine Stock", "🩸 Blood Units", "🛏️ Bed Occupancy", "👩‍⚕️ Staff", "🧰 Equipment", "📊 Usage Analytics"]) 
    
    with tab1:
        st.subheader("Medicine Inventory")
        
        if medicine_inventory is not None:
            st.markdown("<h4>Current Medicine Stock</h4>", unsafe_allow_html=True)
            st.dataframe(medicine_inventory, use_container_width=True)
            
            col_med1, col_med2, col_med3 = st.columns(3)
            with col_med1:
                st.metric("Total Medicine Types", len(medicine_inventory))
            with col_med2:
                avg_stock = medicine_inventory['Total_Stock'].mean()
                st.metric("Avg Stock Per Medicine", f"{int(avg_stock)} units")
            with col_med3:
                low_stock = len(medicine_inventory[medicine_inventory['Total_Stock'] < 300])
                st.metric("Low Stock Items", low_stock, delta_color="inverse")
            
            st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
            
            
            col_med_viz1, col_med_viz2 = st.columns(2)
            
            with col_med_viz1:
                st.markdown("<h4>Medicine Stock Levels</h4>", unsafe_allow_html=True)
                fig_med = px.bar(medicine_inventory, x='Medicine_Name', y='Total_Stock', title='Medicine Stock Levels')
                st.plotly_chart(fig_med, use_container_width=True)
            
            with col_med_viz2:
                st.markdown("<h4>Expiry Days Distribution</h4>", unsafe_allow_html=True)
                fig_expiry = px.scatter(medicine_inventory, x='Medicine_Name', y='Expiry_Days', 
                                       title='Medicine Expiry Timeline')
                st.plotly_chart(fig_expiry, use_container_width=True)
            
            
            st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
            st.markdown("<h4>Medicine Usage in Patient Treatments</h4>", unsafe_allow_html=True)
            medicine_usage = df['Medicine_Used'].value_counts()
            fig_usage = px.bar(medicine_usage, title='Most Used Medicines')
            st.plotly_chart(fig_usage, use_container_width=True)
        else:
            st.warning("Medicine inventory data not available")
    
    with tab2:
        st.subheader("Blood Units Inventory")
        
        if blood_inventory is not None:
            
            st.markdown("<h4>Current Blood Units Stock</h4>", unsafe_allow_html=True)
            st.dataframe(blood_inventory, use_container_width=True)
            
            
            col_blood1, col_blood2, col_blood3 = st.columns(3)
            with col_blood1:
                st.metric("Blood Types Available", len(blood_inventory))
            with col_blood2:
                total_units = blood_inventory['Units_Available'].sum()
                st.metric("Total Units in Stock", total_units)
            with col_blood3:
                critical_stock = len(blood_inventory[blood_inventory['Units_Available'] < 20])
                st.metric("Critical Stock Levels", critical_stock, delta_color="inverse")
            
            st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
            
            
            col_blood_viz1, col_blood_viz2 = st.columns(2)
            
            with col_blood_viz1:
                st.markdown("<h4>Blood Units by Type</h4>", unsafe_allow_html=True)
                fig_blood = px.bar(blood_inventory, x='Blood_Type', y='Units_Available', 
                                  title='Available Blood Units by Type', color='Blood_Type')
                st.plotly_chart(fig_blood, use_container_width=True)
            
            with col_blood_viz2:
                st.markdown("<h4>Blood Demand vs Supply</h4>", unsafe_allow_html=True)
                
                blood_demand = df['Blood_Type'].value_counts()
                blood_supply = blood_inventory.set_index('Blood_Type')['Units_Available']
                
                comparison_data = pd.DataFrame({
                    'Blood Type': blood_demand.index,
                    'Demand': blood_demand.values,
                    'Supply': [blood_supply.get(bt, 0) for bt in blood_demand.index]
                })
                
                fig_demand = px.bar(comparison_data, x='Blood Type', y=['Demand', 'Supply'], 
                                   barmode='group', title='Blood Demand vs Supply')
                st.plotly_chart(fig_demand, use_container_width=True)
        else:
            st.warning("Blood inventory data not available")
    
    
    with tab3:
        st.subheader("Bed Occupancy")
        if bed_inventory is not None:
            st.markdown("<h4>Current Bed Inventory</h4>", unsafe_allow_html=True)
            st.dataframe(bed_inventory, use_container_width=True)
            col_bed1, col_bed2, col_bed3 = st.columns(3)
            with col_bed1:
                total_beds = bed_inventory['Total_Beds'].sum()
                st.metric("Total Beds", int(total_beds))
            with col_bed2:
                occupied = bed_inventory['Occupied_Beds'].sum()
                st.metric("Occupied Beds", int(occupied))
            with col_bed3:
                available = bed_inventory['Available_Beds'].sum()
                st.metric("Available Beds", int(available))
            fig_beds = px.bar(bed_inventory, x='Ward', y=['Total_Beds','Occupied_Beds','Available_Beds'], barmode='group', title='Bed Occupancy by Ward')
            st.plotly_chart(fig_beds, use_container_width=True)
        else:
            st.warning("Bed inventory data not available")

    
    with tab4:
        st.subheader("Staff Management")
        if staff_inventory is not None:
            st.markdown("<h4>Staff Roster</h4>", unsafe_allow_html=True)
            st.dataframe(staff_inventory, use_container_width=True)
            col_s1, col_s2, col_s3 = st.columns(3)
            with col_s1:
                total_staff = len(staff_inventory)
                st.metric("Total Staff", int(total_staff))
            with col_s2:
                on_duty = len(staff_inventory[staff_inventory['On_Duty'].str.lower() == 'yes']) if 'On_Duty' in staff_inventory.columns else 0
                st.metric("On Duty Now", int(on_duty))
            with col_s3:
                roles = staff_inventory['Role'].value_counts().to_dict()
                st.metric("Top Role", max(roles, key=roles.get) if roles else "N/A")
            
            vc = staff_inventory['Role'].value_counts().reset_index()
            vc.columns = ['Role', 'Count']
            fig_roles = px.bar(vc, x='Role', y='Count', title='Staff Count by Role')
            st.plotly_chart(fig_roles, use_container_width=True)
        else:
            st.warning("Staff inventory data not available")

    
    with tab5:
        st.subheader("Medical Equipment Inventory")
        if equipment_inventory is not None:
            st.markdown("<h4>Equipment List</h4>", unsafe_allow_html=True)
            st.dataframe(equipment_inventory, use_container_width=True)
            col_e1, col_e2, col_e3 = st.columns(3)
            with col_e1:
                total_eq = equipment_inventory['Total_Units'].sum()
                st.metric("Total Equipment Units", int(total_eq))
            with col_e2:
                working = equipment_inventory['Units_Working'].sum()
                st.metric("Units Working", int(working))
            with col_e3:
                need_repair = equipment_inventory['Units_Need_Repair'].sum()
                st.metric("Needs Repair", int(need_repair), delta_color='inverse')
            fig_eq = px.bar(equipment_inventory, x='Equipment_Name', y=['Total_Units','Units_Working','Units_Need_Repair'], barmode='group', title='Equipment Status')
            st.plotly_chart(fig_eq, use_container_width=True)
        else:
            st.warning("Equipment inventory data not available")

    with tab6:
        st.subheader("Medical Supplies Usage Analytics")
        
        col_usage1, col_usage2 = st.columns(2)
        
        with col_usage1:
            st.markdown("<h4>Blood Units Required by Status</h4>", unsafe_allow_html=True)
            blood_by_status = df.groupby('Status_Info')['Blood_Units_Required'].sum().sort_values(ascending=False)
            fig_blood_status = px.bar(blood_by_status, title='Blood Units Required by Patient Status')
            st.plotly_chart(fig_blood_status, use_container_width=True)
        
        with col_usage2:
            st.markdown("<h4>Medicine Usage by Disease</h4>", unsafe_allow_html=True)
            disease_medicine = df.groupby('D_name')['Medicine_Stock_Units'].sum().sort_values(ascending=False).head(10)
            fig_disease_med = px.bar(disease_medicine, title='Top 10 Diseases - Medicine Usage')
            st.plotly_chart(fig_disease_med, use_container_width=True)
        
        st.markdown("<hr style='border: 1px solid #ccc;'>", unsafe_allow_html=True)
        
        col_usage3, col_usage4 = st.columns(2)
        
        with col_usage3:
            st.markdown("<h4>Blood Usage by Admission Type</h4>", unsafe_allow_html=True)
            blood_by_admission = df.groupby('Type_Of_Admission')['Blood_Units_Required'].sum()
            fig_blood_admission = px.pie(values=blood_by_admission, names=blood_by_admission.index, 
                                        title='Blood Units by Admission Type')
            st.plotly_chart(fig_blood_admission, use_container_width=True)
        
        with col_usage4:
            st.markdown("<h4>Overall Supply Utilization</h4>", unsafe_allow_html=True)
            total_blood_used = df['Blood_Units_Required'].sum()
            total_medicine_used = df['Medicine_Stock_Units'].sum()
            
            utilization_data = pd.DataFrame({
                'Supply Type': ['Blood Units', 'Medicine Units'],
                'Units Used': [total_blood_used, total_medicine_used]
            })
            
            fig_utilization = px.bar(utilization_data, x='Supply Type', y='Units Used', 
                                    title='Total Supply Utilization')
            st.plotly_chart(fig_utilization, use_container_width=True)
