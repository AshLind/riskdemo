from ._anvil_designer import barplotsTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

import plotly.graph_objects as go


class barplots(barplotsTemplate):
  def __init__(self, in_jobid, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.
    if in_drill == 1:
      ylist = [r['Plot_Variables_1'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))]
    elif in_drill == 2:
      ylist = [r['Plot_Variables_2'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))] 
    elif in_drill == 3:
      ylist = [r['Plot_Variables_3'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))]  
    elif in_drill == 4:
      ylist = [r['Plot_Variables_4'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))]  
      
    xlist = [r['VaR_Bar'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))]
    colors = [r['ColorValue'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1))]
    plt = go.Figure(go.Bar(x=xlist, y=ylist, orientation='h', barmode="stack", marker_color=colors,  marker_line_color='black', marker_line_width=2))
    # print(xlist)
    # print(ylist)
    # print(colors)
    # , color='Color',
    #               color_discrete_sequence=["red", "green", "blue"],
    #               hover_data=["VaR_Bar"])
    
    self.barplot.figure = plt
