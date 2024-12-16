from ._anvil_designer import StressResultsPageTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class StressResultsPage(StressResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.

    
  def form_show(self, **event_args):
    """This method is called when the form is shown on the page"""
    self.reset_links()
    self.StressResultsButton.role = 'selected'

    #     fig, sunfig = anvil.server.call('create_fig', 1952)  
    # self.plot_1.figure = sunfig
    # pass