from ._anvil_designer import homePageTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class homePage(homePageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def reset_links(self, **event_args):
    self.positionManageButton.role = ''
    self.appSetupButton.role = ''    
    self.onDemandButton.role = ''
    self.scheduleButton.role = ''
    self.varResultsButton.role = ''
    self.stressResultsButton.role = ''
    self.aboutAppButton.role = ''
   
  def positionManageButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def appSetupButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('appSetupPage')

  def onDemandButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('onDemandPage')

  def scheduleButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('schedulePage')

  def aboutAppButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('aboutAppPage')

  def varResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('varResultsPage')

  def stressResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('stressResultsPage')

  def aboutAppButton_click(self, **event_args):
    """This method is called when the Link is shown on the screen"""
    open_form('aboutAppPage')

  def form_show(self, **event_args):
    """This method is called when the form is shown on the screen"""
    self.layout.reset_links()
    open_form('aboutAppPage')
