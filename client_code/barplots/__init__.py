from ._anvil_designer import barplotsTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

import pandas as pd
import plotly.express as px



class barplots(barplotsTemplate):
  def __init__(self, in_jobid, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.
    dfx = pd.read_csv('/home/linuxtest/anvil/VaR_PieNested.csv')
    dfxx = dfx[(dfx["AggScheme"] == 'RegionBookStratCrv') & (dfx["Drill_Level"] == 4)]
    h = px.bar(dfxx, x='VaR_Bar', y='Plot_Variables_3', text='VaR_Bar', orientation='h', color='Color',
                  color_discrete_sequence=["red", "green", "blue"],
                  hover_data=["VaR_Bar"])
    h.show()
    
    piedetail = list(
      set(
        [
          (r["Plot_Variables_4"])
          for r in app_tables.var_plots.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill,
              Plot_Variables_4=q.not_(q.like("%VaR_%")),
            )
          )
        ]
      )
    )
    if in_pie <= len(piedetail):
      if in_drill == 1:
        values_out = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_1=piedetail[in_pie - 1],
              Level2=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_out = [
          r["Level1"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_1=piedetail[in_pie - 1],
              Level2=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        values_in = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_1=piedetail[in_pie - 1],
              Level2=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_in = [
          r["Level2"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_1=piedetail[in_pie - 1],
              Level2=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
      elif in_drill == 2:
        # print('piedetail:')
        # print(piedetail)
        # print(piedetail[in_pie-1])
        # print('in_drill:')
        # print(in_drill)
        values_out = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_2=piedetail[in_pie - 1],
              Level3=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_out = [
          r["Level3"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_2=piedetail[in_pie - 1],
              Level3=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        values_in = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_2=piedetail[in_pie - 1],
              Level3=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_in = [
          r["Level3"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_2=piedetail[in_pie - 1],
              Level3=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        # print(piedetail)
        # print(values_out)
        # print(values_in)
        # print(labels_out)
        # print(labels_in)
      elif in_drill == 3:
        values_out = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_3=piedetail[in_pie - 1],
              Level4=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_out = [
          r["Level4"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_3=piedetail[in_pie - 1],
              Level4=q.none_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        values_in = [
          r["VaR_Pie"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_3=piedetail[in_pie - 1],
              Level4=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        labels_in = [
          r["Level4"]
          for r in app_tables.var_graphics.search(
            q.all_of(
              JobID=in_jobid,
              AggScheme=in_aggscheme,
              Drill_Level=in_drill + 1,
              Plot_Variables_3=piedetail[in_pie - 1],
              Level4=q.any_of("VaR_Hedge", "VaR_Net"),
            )
          )
        ]
        # print(piedetail)
        # print(values_out)
        # print(values_in)
        # print(labels_out)
        # print(labels_in)
      data = [
        # Inner donut
        go.Pie(
          values=values_in,
          labels=labels_in,
          domain={"x": [0.3, 0.7], "y": [0.2, 0.8]},
          hole=0,
          direction="clockwise",
          sort=False,
          showlegend=False,
        ),
        # Individual components (outer donut)
        go.Pie(
          values=values_out,
          labels=labels_out,
          domain={"x": [0.1, 0.9], "y": [0, 1]},
          hole=0.75,
          direction="clockwise",
          sort=False,
          showlegend=False,
          title=dict(text="Reference", position="top center"),
        ),
      ]
      plt = go.Figure(data=data, layout={"title": piedetail[in_pie - 1]})
      self.plot_pie.figure = plt
