from ._anvil_designer import homePageTemplate
from anvil import *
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
    self.positionPage.role = ''
    self.about_us_link.role = ''
  
  def positionManageButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def appSetupButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('appSetupPage')

  def onDemandButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def scheduleButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def aboutAppButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def aboutUserButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def varResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')

  def stressResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('positionPage')
