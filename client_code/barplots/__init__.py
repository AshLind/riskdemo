from ._anvil_designer import barplotsTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

import plotly.express as px




class barplots(barplotsTemplate):
  def __init__(self, in_jobid, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.
    bardf = [app_tables.var_plots.search(
            q.all_of(JobID=in_jobid,
                      AggScheme=in_aggscheme))]
    plt = px.bar(bardf, x='VaR_Bar', y='Plot_Variables_3', text='VaR_Bar', orientation='h', color='Color',
                  color_discrete_sequence=["red", "green", "blue"],
                  hover_data=["VaR_Bar"])
    
    self.barplot.figure = plt
