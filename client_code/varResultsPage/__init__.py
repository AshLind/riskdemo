from ._anvil_designer import varResultsPageTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables



class varResultsPage(varResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    fig2007, fig2002, fig1952, sunfig = anvil.server.call('create_fig')     

    # Any code you write here will run before the form opens.
  def form_show(self, **event_args):
    """This method is called when the form is shown on the page"""
    self.layout.reset_links()
    self.layout.varResultsButton.role = 'selected'

  def outlined_button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    # fig2007, fig2002, fig1952, sunfig = anvil.server.call('create_fig')  
    self.plot_1.figure = fig2007
    pass

  def outlined_button_2_click(self, **event_args):
    """This method is called when the button is clicked"""
    # fig2007, fig2002, fig1952, sunfig = anvil.server.call('create_fig')  
    self.plot_1.figure = fig2002
    pass

  def outlined_button_3_click(self, **event_args):
    """This method is called when the button is clicked"""
    # fig2007, fig2002, fig1952, sunfig = anvil.server.call('create_fig')  
    self.plot_1.figure = sunfig
    pass
      

