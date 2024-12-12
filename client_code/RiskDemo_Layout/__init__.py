from ._anvil_designer import RiskDemo_LayoutTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class RiskDemo_Layout(RiskDemo_LayoutTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.layout.navigation_rail_vertical_align = "center"
    self.layout.navigation_rail_collapse_to = "True"

    # Any code you write here will run before the form opens.

  def reset_links(self, **event_args):
    self.PositionButton.role = ''
    self.SetupButton.role = ''    
    self.OnDemandButton.role = ''
    self.ScheduleButton.role = ''
    self.VaRResultsButton.role = ''
    self.StressResultsButton.role = ''
    self.AboutButton.role = ''
  
  def HomeButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('RiskDemo')
  
  def AboutButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('AboutPage')
    
  def PositionButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('PositionPage')

  def SetupButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('SetupPage')

  def OnDemandButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('OnDemandPage')

  def ScheduleButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('SchedulePage')

  def VaRResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('VaRResultsPage')

  def StressResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    open_form('StressResultsPage')
