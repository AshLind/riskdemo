from ._anvil_designer import singlepieTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

import plotly.graph_objects as go


class singlepie(singlepieTemplate):
  def __init__(self, in_jobid, in_businessdate, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    items = app_tables.plants.search()
    values_out = [r['VaR_Pie'] for r in app_tables.var_plots.search(q.all_of(JobID=in_jobid,
                                                                        BusinessDate=in_businessdate,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    labels_out = [r['Level4'] for r in app_tables.var_plots.search(q.all_of(JobID=in_jobid,
                                                                        BusinessDate=in_businessdate,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    values_in = [r['VaR_Pie'] for r in app_tables.var_plots.search(q.all_of(JobID=in_jobid,
                                                                        BusinessDate=in_businessdate,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    labels_in = [r['Level4'] for r in app_tables.var_plots.search(q.all_of(JobID=in_jobid,
                                                                        BusinessDate=in_businessdate,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]

    data = [
        # Inner donut
        go.Pie(values=values_in,
           labels=labels_in,
           domain={'x': [0.3, 0.7], 'y': [0.2, 0.8]},
           hole=0,
           direction='clockwise',
           sort=False,
           showlegend=False,
           ),
        # Individual components (outer donut)
        go.Pie(values=values_out,
           labels=labels_out,
           domain={'x': [0.1, 0.9], 'y': [0, 1]},
           hole=0.75,
           direction='clockwise',
           sort=False,
           showlegend=False,
           title=dict(text='Reference',
                      position='top center'
                      ),
           )
        ]
    
    plt = go.Figure(data=data, layout={'title': 'Nested Pie Chart'})
    self.plot_pie.figure = plt