from ._anvil_designer import RiskDemo_LayoutTemplate
from anvil import *
import anvil.facebook.auth
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

from ..VaRResultsPage import VaRResultsPage
from ..StressResultsPage import StressResultsPage

class RiskDemo_Layout(RiskDemo_LayoutTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.layout.show_sidesheet = False
    self.layout.navigation_rail_vertical_align = "top"
    self.HomeButton.selected = False
    self.AboutButton.selected = False
    self.PositionButton.selected = False
    self.AdminButton.selected = False
    self.OnDemandButton.selected = False
    self.VaRResultsButton.selected = False
    self.StressResultsButton.selected = False
    self.DataloadButton.selected = False
    self.AboutButton.selected = False

    # Any code you write here will run before the form opens.
  def HomeButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('RiskDemo')
  
  def AboutButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('AboutPage')    
    
  def PositionButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('PositionPage')

  def AdminButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('AdminPage')

  def OnDemandButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('OnDemandPage')
    
  def DataloadButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('UploadPage')

  def ScheduleButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('SchedulePage')

  def VaRResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.VaRResultsButton.selected = True
    self.layout.show_sidesheet = False
    open_form('VaRResultsPage')

  def StressResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    open_form('StressResultsPage')
