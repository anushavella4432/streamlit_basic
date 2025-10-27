import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.title("Crazy Data Explorer App 🚀")
st.write("Upload any CSV file and explore it like a boss!")

# Upload CSV
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("File loaded successfully!")
    
    # Show dataframe
    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Show summary
    st.subheader("Summary Statistics")
    st.write(df.describe())

    # Show columns
    st.subheader("Columns")
    st.write(df.columns.tolist())

    # Select column for plotting
    numeric_cols = df.select_dtypes(['float', 'int']).columns
    if numeric_cols.any():
        st.subheader("Visualize Data")
        col_to_plot = st.selectbox("Select column to plot", numeric_cols)

        # Histogram with matplotlib
        st.write("Histogram")
        fig, ax = plt.subplots()
        sns.histplot(df[col_to_plot], kde=True, ax=ax)
        st.pyplot(fig)

        # Boxplot with Plotly
        st.write("Boxplot")
        fig2 = px.box(df, y=col_to_plot)
        st.plotly_chart(fig2)

        # Scatter plot with two columns
        if len(numeric_cols) > 1:
            st.write("Scatter Plot")
            x_axis = st.selectbox("X-axis", numeric_cols, index=0)
            y_axis = st.selectbox("Y-axis", numeric_cols, index=1)
            fig3 = px.scatter(df, x=x_axis, y=y_axis, color=y_axis)
            st.plotly_chart(fig3)
