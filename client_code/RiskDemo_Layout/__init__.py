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

    # Any code you write here will run before the form opens.
  def HomeButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = "theme:Primary"
    self.HomeButton.leading_icon_color =  "theme:On Primary"
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""
    open_form('RiskDemo')
  
  def AboutButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = "theme:Primary"
    self.AboutButton.leading_icon_color =  "theme:On Primary"
    open_form('AboutPage')    
    
  def PositionButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = "theme:Primary"
    self.PositionButton.leading_icon_color =  "theme:On Primary"
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""    
    open_form('PositionPage')

  def AdminButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = "theme:Primary"
    self.AdminButton.leading_icon_color =  "theme:On Primary"
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""   
    open_form('AdminPage')

  def OnDemandButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = "theme:Primary"
    self.OnDemandButton.leading_icon_color =  "theme:On Primary"
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""   
    open_form('OnDemandPage')
    
  def DataloadButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False    
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = "theme:Primary"
    self.DataloadButton.leading_icon_color =  "theme:On Primary"
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""
    open_form('UploadPage')

  def VaRResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = "theme:Primary"
    self.VaRResultsButton.leading_icon_color =  "theme:On Primary"
    self.StressResultsButton.background_color = ""
    self.StressResultsButton.leading_icon_color =  ""
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""
    open_form('VaRResultsPage')

  def StressResultsButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    self.layout.show_sidesheet = False
    self.HomeButton.background_color = ""
    self.HomeButton.leading_icon_color =  ""
    self.AdminButton.background_color = ""
    self.AdminButton.leading_icon_color =  ""
    self.OnDemandButton.background_color = ""
    self.OnDemandButton.leading_icon_color =  ""
    self.PositionButton.background_color = ""
    self.PositionButton.leading_icon_color =  ""
    self.VaRResultsButton.background_color = ""
    self.VaRResultsButton.leading_icon_color =  ""
    self.StressResultsButton.background_color = "theme:Primary"
    self.StressResultsButton.leading_icon_color =  "theme:On Primary"
    self.DataloadButton.background_color = ""
    self.DataloadButton.leading_icon_color =  ""
    self.AboutButton.background_color = ""
    self.AboutButton.leading_icon_color =  ""
    open_form('StressResultsPage')
