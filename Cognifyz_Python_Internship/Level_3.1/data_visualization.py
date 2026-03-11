# Intern Name: Chinni Yugandhar
# Task: Data Visualization Tool
# Description: Creates interactive visualization using Plotly
import  pandas as pd
import plotly.express as px
data = pd.read_csv("data.csv")
fig=px.line(
    data,
    x="month",
    y="sales",
    title="Monthly Sales Analysis",
    markers=True
)
fig.show()