import anvil.facebook.auth
import anvil.files
from anvil.files import data_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import plotly.graph_objects as go
import anvil.server
import datetime
import anvil.js

import pandas as pd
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
def add_jobdef(jddata):
  print(jddata)
  if jddata.get('JobDef') and jddata.get('AggScheme') and jddata.get('PositionGroup') and jddata.get('Price_Group') and jddata.get('Analysis_Type') and jddata.get('Alpha') and jddata.get('Lambda'):
      app_tables.job_definition.add_row(**jddata)

@anvil.server.callable
def update_jobdef(jdef, jddata):
  if jddata['JobDef'] and jddata['AggScheme'] and jddata['PositionGroup'] and jddata['Price_Group'] and jddata['Analysis_Type'] and jddata['Alpha'] and jddata['Lambda']:
    jdef.update(**jddata)

@anvil.server.callable
def delete_jobdef(jdef):
    jdef.delete()
  
@anvil.server.callable
def add_agg(adata):
  if adata.get('AggregationGroup') and adata.get('AggregationScheme') and adata.get('Level1'):
      app_tables.aggregation_group.add_row(**adata)

@anvil.server.callable
def update_agg(agg, adata):
  if adata['AggregationGroup'] and adata['AggregationScheme'] and adata['Level1']:
    agg.update(**adata)
    
@anvil.server.callable
def delete_agg(aggrow):
    aggrow.delete()

@anvil.server.callable
def add_posgrp(pdata):
  print(pdata)
  if pdata.get('PositionGroup') and pdata.get('PosBaseDate'):
      app_tables.position_group.add_row(**pdata)

@anvil.server.callable
def update_posgrp(pos, pdata):
  print(pdata)
  if pdata['PositionGroup'] and pdata['PosBaseDate']:
    pos.update(**pdata)
    
@anvil.server.callable
def delete_posgrp(posrow):
    posrow.delete()


@anvil.server.callable
def add_prcgrp(pdata):
  if pdata.get('PriceGroup') and pdata.get('PriceBaseDate'):
      app_tables.price_group.add_row(**pdata)

@anvil.server.callable
def update_prcgrp(prc, pdata):
  if pdata['PriceGroup'] and pdata['PriceBaseDate']:
    prc.update(**pdata)
    
@anvil.server.callable
def delete_prcgrp(prcrow):
    prcrow.delete()
  
# @anvil.server.callable
# def create_fig(year):
#   df = px.data.gapminder().query("year == year")

#   fig = px.treemap(df, path=[px.Constant("world"), 'continent', 'country'], values='pop',
#                   color='lifeExp', hover_data=['iso_alpha'],
#                   color_continuous_scale='RdBu',
#                   color_continuous_midpoint=np.average(df['lifeExp'], weights=df['pop']))
#   fig.update_layout(margin = dict(t=25, l=25, r=25, b=25))


#   sunfig =go.Figure(go.Sunburst( ids=[
#     "North America", "Europe", "Australia", "North America - Football", "Soccer",
#     "North America - Rugby", "Europe - Football", "Rugby",
#     "Europe - American Football","Australia - Football", "Association",
#     "Australian Rules", "Autstralia - American Football", "Australia - Rugby",
#     "Rugby League", "Rugby Union"
#   ],
#   labels= [
#     "North<br>America", "Europe", "Australia", "Football", "Soccer", "Rugby",
#     "Football", "Rugby", "American<br>Football", "Football", "Association",
#     "Australian<br>Rules", "American<br>Football", "Rugby", "Rugby<br>League",
#     "Rugby<br>Union"
#   ],
#   parents=[
#     "", "", "", "North America", "North America", "North America", "Europe",
#     "Europe", "Europe","Australia", "Australia - Football", "Australia - Football",
#     "Australia - Football", "Australia - Football", "Australia - Rugby",
#     "Australia - Rugby"
#   ], ))
#   sunfig.update_layout(margin = dict(t=0, l=0, r=0, b=0))
#   return fig, sunfig


@anvil.server.callable
def get_StructureData():
    with open(data_files['VaR_Structure_Essential.csv']) as f:
      StructureDF = pd.read_csv(f)
      StructureDF = StructureDF[(StructureDF["JobID"] == 'DailyVaR_19941019') & 
                                (StructureDF["BusinessDate"] == 19941019) &
                                (StructureDF["AggScheme"]=='RegionBookStratCrv')]
      ids = StructureDF['Ucell'].to_list()
      parents = StructureDF['Uparent'].to_list()
      labels = StructureDF['Cell'].to_list()
      text = StructureDF['Structure_Label'].to_list()
      return ids, parents, labels, text

@anvil.server.callable
@tables.in_transaction
def send_rows_to_server(table, rows):
  for insert_row in rows:
      table.add_row(**insert_row)
  return True

