import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

data = pd.read_csv("data science/covid_data.csv")
data.set_index("OBJECTID")

print(data.head(5))

data = data[["Province_State", "Country_Region", "Last_Update", "Lat", "Long_", "Confirmed", "Recovered", "Deaths", "Active"]]
data.columns = ("State","Country","Last Update","Lat","Long", "Confirmed", "Recovered", "Deaths", "Active")

print(data.head(10))
data["State"].fillna(value = "", inplace = True)

print(data.head(10))

import datetime as dt

def convertTime(t):
    t= int(t)
    return dt.datetime.fromtimestamp(t)

data = data.dropna(subset = ["Last Update"])
data["Last Update"] = data["Last Update"] / 1000
data["Last Update"] = data["Last Update"].apply(convertTime)

print(data.head(10))

top10_confirmed = pd.DataFrame(data.groupby("Country")["Confirmed"].sum().nlargest(10).sort_values(ascending=False))
top10_recovery = pd.DataFrame(data.groupby("Country")["Recovered"].sum().nlargest(10).sort_values(ascending=False))
top10_active = pd.DataFrame(data.groupby("Country")["Active"].sum().nlargest(10).sort_values(ascending=False))
top10_deaths = pd.DataFrame(data.groupby("Country")["Deaths"].sum().nlargest(10).sort_values(ascending=False))

print(top10_confirmed)

fig1 = px.scatter(top10_confirmed,x = top10_confirmed.index, y = "Confirmed", size = "Confirmed", size_max = 120,color = top10_confirmed.index, title = "Top 10 Countries by Confirmed Cases")
fig1.write_html("first_figure.html", auto_open = True)

fig2 = px.bar(top10_recovery,x = top10_recovery.index, y = "Recovered",  color = top10_recovery.index, title = "Top 10 Countries by Recovered Cases")
fig2.write_html("second_figure.html", auto_open = True)

fig3 = px.pie(top10_active,names=top10_active.index,values="Active",color=top10_active.index,title="Top 10 Countries by Active Cases")
fig3.write_html("third_figure.html", auto_open=True)

fig4 = px.scatter(top10_deaths,x = top10_deaths.index, y = "Deaths", size = "Deaths", size_max = 120,color = top10_deaths.index, title = "Top 10 Countries by Death Cases")
fig4.write_html("fourth_figure.html", auto_open = True)


# USA
topstates_us = data["Country"] == "US"
topstates_us = data[topstates_us].nlargest(5, "Confirmed")
# Brazil
topstates_brazil = data["Country"] == "Brazil"
topstates_brazil = data[topstates_brazil].nlargest(5, "Confirmed")
# India
topstates_india = data["Country"] == "India"
topstates_india= data[topstates_india].nlargest(5, "Confirmed")
# Russia
topstates_russia = data["Country"] == "Russia"
topstates_russia = data[topstates_russia].nlargest(5, "Confirmed")

## USA
fig5 = go.Figure(data = [
    go.Bar(name = "Active Cases", x = topstates_us["Active"], y = topstates_us["State"], orientation="v"),
    go.Bar(name = "Death Cases", x = topstates_us["Deaths"], y = topstates_us["State"], orientation="v")
])
fig5.update_layout(title = "Most Affected States in USA", height = 600)
fig5.write_html("fifth_figure.html", auto_open = True)
## Brazil
fig6 = go.Figure(data = [
    go.Bar(name = "Recovered Cases", x = topstates_brazil["State"], y = topstates_brazil["Recovered"]),
    go.Bar(name = "Active Cases", x = topstates_brazil["State"], y = topstates_brazil["Active"]),
    go.Bar(name = "Death Cases", x = topstates_brazil["State"], y = topstates_brazil["Deaths"])
])
fig6.update_layout(title = "Most Affected States in Brazil", barmode = "stack", height = 600)
fig6.write_html("sixth_figure.html", auto_open = True)
## India
fig7 = go.Figure(data = [
    go.Bar(name = "Active Cases", x = topstates_india["State"], y = topstates_india["Active"]),
    go.Bar(name = "Death Cases", x = topstates_india["State"], y = topstates_india["Deaths"])
])
fig7.update_layout(title = "Most Affected States in India", barmode = "stack", height = 600)
fig7.write_html("seventh_figure.html", auto_open = True)