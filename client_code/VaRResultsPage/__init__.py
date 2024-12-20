from ._anvil_designer import VaRResultsPageTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class VaRResultsPage(VaRResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    Structure =  anvil.server.call('get_StructureData')  
    AggStruct = Structure[Structure["AggScheme"]=='RegionBookStratCrv']
    ids = AggStruct['Cell']
    parents = AggStruct['Parent']
    labels = AggStruct['Cell']
    text = AggStruct['VaR_Bar']
#
    fig=go.Figure(go.Sunburst(
    ids=ids,
    labels=labels,
    parents=parents,
    text=text,
    maxdepth=-1))
    fig.update_layout(margin = dict(t=0, l=0, r=0, b=0.5))
    self.VaR_Structure
    pass

  def outlined_button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    fig, sunfig = anvil.server.call('create_fig', 2007)  
    self.plot_1.figure = fig
    pass

  def outlined_button_2_click(self, **event_args):
    """This method is called when the button is clicked"""
    fig, sunfig = anvil.server.call('create_fig',2002)  
    self.plot_1.figure = fig
    pass

  def outlined_button_3_click(self, **event_args):
    """This method is called when the button is clicked"""
    fig, sunfig = anvil.server.call('create_fig', 1952)  
    self.plot_1.figure = sunfig
    pass
      
