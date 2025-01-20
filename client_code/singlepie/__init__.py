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
  def __init__(self, in_jobid, in_aggscheme, in_drill, in_pie, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.
    piedetail = list(set([(r['Plot_Variables_4']) for r in app_tables.var_plots.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill,
                                                                        Plot_Variables_4 = q.not_(q.like('%VaR_%'))
                                                                        ))]))
    if in_pie <= len(piedetail):
      if in_drill == 1:
        values_out = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_1 = piedetail[in_pie-1],
                                                                        Level2 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_out = [r['Level1'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_1 = piedetail[in_pie-1],
                                                                        Level2 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        values_in = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_1 = piedetail[in_pie-1],
                                                                        Level2 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_in = [r['Level2'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_1 = piedetail[in_pie-1],
                                                                        Level2 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
      elif in_drill == 2:
        # print('piedetail:')
        # print(piedetail)
        # print(piedetail[in_pie-1])
        # print('in_drill:')
        # print(in_drill)
        values_out = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_2 = piedetail[in_pie-1],
                                                                        Level3 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_out = [r['Level3'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_2 = piedetail[in_pie-1],
                                                                        Level3 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        values_in = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_2 = piedetail[in_pie-1],
                                                                        Level3 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_in = [r['Level3'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_2 = piedetail[in_pie-1],
                                                                        Level3 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        # print(piedetail)
        # print(values_out)
        # print(values_in)
        # print(labels_out)
        # print(labels_in)
      elif in_drill == 3:
        values_out = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_3 = piedetail[in_pie-1],
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_out = [r['Level4'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_3 = piedetail[in_pie-1],
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        values_in = [r['VaR_Pie'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_3 = piedetail[in_pie-1],
                                                                        Level4 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        labels_in = [r['Level4'] for r in app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
                                                                        AggScheme=in_aggscheme,
                                                                        Drill_Level=in_drill+1,
                                                                        Plot_Variables_3 = piedetail[in_pie-1],
                                                                        Level4 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
        # print(piedetail)
        # print(values_out)
        # print(values_in)
        # print(labels_out)
        # print(labels_in)
      data = [
        # Inner donut
        go.Pie(values=values_in,
           labels=labels_in,
           domain={'x': [0.2, 0.8], 'y': [0.1, 0.9]},
           marker={'colors': ['#CB4335', '#2E86C1', '#64C12E'],
                   'line': {'color': '#444', 'width': 4}},
           marker_line_color='black', marker_line_width=1,
           hole=0,
           direction='clockwise',
           sort=False,
           showlegend=False,
           ),
        # Individual components (outer donut)
        go.Pie(values=values_out,
           labels=labels_out,
           domain={'x': [0.1, 0.9], 'y': [0, 1.0]},
           marker={'colors': ['#CB4335', '#2E86C1', '#64C12E'],
                   'line': {'color': '#444', 'width': 4}},
           marker_line_color='black', marker_line_width=1,
           hole=0.75,
           direction='clockwise',
           sort=False,
           showlegend=False,
           name='',
           # title=dict(text='Reference',
           #            position='top center'
           #            ),
           )
        ]
      plt = go.Figure(data=data, layout={'title': piedetail[in_pie-1]})
      self.plot_pie.figure = plt

      