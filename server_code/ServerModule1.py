import anvil.files
from anvil.files import data_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import pandas as pd
import plotly.graph_objects as go

import anvil.server


import plotly.express as px
import numpy as np

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#

@anvil.server.callable
def create_fig():
  df2007 = px.data.gapminder().query("year == 2007")
  df2002 = px.data.gapminder().query("year == 2002")
  df1952 = px.data.gapminder().query("year == 1952")

  fig2007 = px.treemap(df2007, path=[px.Constant("world"), 'continent', 'country'], values='pop',
                  color='lifeExp', hover_data=['iso_alpha'],
                  color_continuous_scale='RdBu',
                  color_continuous_midpoint=np.average(df2007['lifeExp'], weights=df2007['pop']))

  fig2002 = px.treemap(df2002, path=[px.Constant("world"), 'continent', 'country'], values='pop',
                  color='lifeExp', hover_data=['iso_alpha'],
                  color_continuous_scale='RdBu',
                  color_continuous_midpoint=np.average(df2002['lifeExp'], weights=df2002['pop']))
  
  fig1952 = px.treemap(df1952, path=[px.Constant("world"), 'continent', 'country'], values='pop',
                  color='lifeExp', hover_data=['iso_alpha'],
                  color_continuous_scale='RdBu',
                  color_continuous_midpoint=np.average(df1952['lifeExp'], weights=df1952['pop']))

  # dfmtm = pd.read_csv(data_files['sunburstvar.csv'])
  
  # sunfig =go.Figure(go.Sunburst(ids=dfmtm['ID'],labels=dfmtm['ID'],  parents=dfmtm['Parent'], values=dfmtm['VaR'], branchvalues="total" ))
  
  
  sunfig =go.Figure(go.Sunburst(ids=[
    "North America", "Europe", "Australia", "North America - Football", "Soccer",
    "North America - Rugby", "Europe - Football", "Rugby",
    "Europe - American Football","Australia - Football", "Association",
    "Australian Rules", "Autstralia - American Football", "Australia - Rugby",
    "Rugby League", "Rugby Union"
  ],
  labels= [
    "North<br>America", "Europe", "Australia", "Football", "Soccer", "Rugby",
    "Football", "Rugby", "American<br>Football", "Football", "Association",
    "Australian<br>Rules", "American<br>Football", "Rugby", "Rugby<br>League",
    "Rugby<br>Union"
  ],
  parents=[
    "", "", "", "North America", "North America", "North America", "Europe",
    "Europe", "Europe","Australia", "Australia - Football", "Australia - Football",
    "Australia - Football", "Australia - Football", "Australia - Rugby",
    "Australia - Rugby"
  ],
  ))
  sunfig.update_layout(margin = dict(t=0, l=0, r=0, b=0))
  fig2007.update_layout(margin = dict(t=25, l=25, r=25, b=25))
  fig2002.update_layout(margin = dict(t=25, l=25, r=25, b=25))
  fig1952.update_layout(margin = dict(t=25, l=25, r=25, b=25))
  
  return fig2007, fig2002, fig1952, sunfig


