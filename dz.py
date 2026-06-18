import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd

# завдання 1

# np.random.seed(42)
# n = 80

# colors = {'A': '#FF6F61', 'B': '#6B5B95', 'C': '#1f77b4'}

# df = pd.DataFrame({
#     "Feature1": np.random.normal(0, 1, n),
#     "Feature2": np.random.normal(0, 1, n),
#     "Feature3": np.random.normal(0, 1, n),
#     "Category": np.random.choice(['A', 'B', 'C'], n)
# })

# fig = go.Figure()


# for cat in ['A', 'B', 'C']:
#     subset = df[df['Category'] == cat]
#     fig.add_trace(go.Scatter3d(
#         x=subset['Feature1'],
#         y=subset['Feature2'],
#         z=subset['Feature3'],
#         mode='markers',
#         name=cat,
#         marker=dict(size=6, color=colors[cat], opacity=0.85),
#         visible=True
#     ))

# fig.show()

# завдання 2

np.random.seed(42)
x = np.random.normal(0, 1, 500)
y = np.random.normal(0, 1, 500)
z = np.random.normal(0, 1, 500)

fig = go.Figure(go.Histogram3d(
    x=x, y=y, z=z,
    colorscale='Blues',
    opacity=0.75,
    nbinsx=10, nbinsy=10, nbinsz=10
))

fig.update_layout(
    title="3D Гістограма",
    scene=dict(xaxis_title="X", yaxis_title="Y", zaxis_title="Z"),
    height=700
)

fig.show()

# завдання 4

# df = pd.DataFrame({
#     "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
#     "lat": [40.7128, 34.0522, 41.8781, 29.7604, 33.4484],
#     "lon": [-74.0060, -118.2437, -87.6298, -95.3698, -112.0740],
#     "Sales": [1000, 1500, 800, 1200, 900]
# })

# fig = go.Figure(go.Scattergeo(
#     lat = df["lat"],
#     lon = df["lon"],
#     text = df["City"],
#     mode = 'markers',
#     marker = dict(
#         size=[10, 15, 8, 12, 11],           
#         color=[1000, 1500, 800, 1200, 900],
#         colorscale = 'Viridis',
#         colorbar_title = "Масштаб"
#     )
# ))
# fig.update_layout(
#     title = 'Географічна карта міст',
#     geo_scope='world'
# )
# fig.show()