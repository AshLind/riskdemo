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

    # Any code you write here will run before the form opens.
  def form_show(self, **event_args):
    """This method is called when the form is shown on the page"""
    self.reset_links()
    self.VaRResultsButton.role = 'selected'

    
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
      
