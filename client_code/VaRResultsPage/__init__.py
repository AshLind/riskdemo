from ._anvil_designer import VaRResultsPageTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables.query as q
from anvil.tables import app_tables
import plotly.graph_objects as go


class VaRResultsPage(VaRResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    # ids, parents, labels, text = anvil.server.call('get_StructureData')
      # StructureDF = StructureDF[(StructureDF["JobID"] == 'DailyVaR_19941019') & 
      #                           (StructureDF["BusinessDate"] == 19941019) &
      #                           (StructureDF["AggScheme"]=='RegionBookStratCrv')]
      # ids = StructureDF['Ucell'].to_list()
      # parents = StructureDF['Uparent'].to_list()
      # labels = StructureDF['Cell'].to_list()
      # text = StructureDF['Structure_Label'].to_list()
    ids = [r['Ucell'] for r in app_tables.var_structure.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv'))]           
    labels = [r['Cell'] for r in app_tables.var_structure.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv'))]
    parents = [r['Uparent'] for r in app_tables.var_structure.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv'))]
    text = [r['Structure_Label'] for r in app_tables.var_structure.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv'))]
    fig=go.Figure(go.Sunburst(
    ids=ids,
    labels=labels,
    parents=parents,
    text=text,    
    maxdepth=-1))
    
    fig.update_layout(margin = dict(t=0, l=0, r=0, b=0))
    self.VaR_Structure.figure = fig
    pass


  def slider_1_change(self, **event_args):
    """This method is called when the value of the component is changed"""
    
    values_out = [r['VaR_Pie'] for r in app_tables.var_plots.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv',
                                                                        Drill_Level=4,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    labels_out = [r['Level4'] for r in app_tables.var_plots.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv',
                                                                        Drill_Level=4,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.none_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    values_in = [r['VaR_Pie'] for r in app_tables.var_plots.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv',
                                                                        Drill_Level=4,
                                                                        Level3 = 'Strategy1',
                                                                        Level4 = q.any_of('VaR_Hedge', 'VaR_Net'))
                                                                        )]
    labels_in = [r['Level4'] for r in app_tables.var_plots.search(q.all_of(JobID='DailyVaR_19941019',
                                                                        BusinessDate='19941019',
                                                                        AggScheme='RegionBookStratCrv',
                                                                        Drill_Level=4,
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
    self.plot_3.figure = plt
    self.plot_4.figure = plt
    self.plot_5.figure = plt
    

    
    pass
  



  
  # def outlined_button_1_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig', 2007)  
  #   self.plot_1.figure = fig
  #   pass

  # def outlined_button_2_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig',2002)  
  #   self.plot_1.figure = fig
  #   pass

  # def outlined_button_3_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig', 1952)  
  #   self.plot_1.figure = sunfig
  #   pass

      
