from ._anvil_designer import VaRResultsPageTemplate
from anvil import *
import anvil.facebook.auth
import anvil.server
import anvil.users
import anvil.tables as tables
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
    # self.plot_3.figure = fig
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
      
