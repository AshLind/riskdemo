
from ._anvil_designer import PositionPageTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

class PositionPage(PositionPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    
    media=self.file_loader_1.file
    anvil.server.call('add_table', media)
    alert('check the Data Tables in the IDE', title='records have been added to your data table')

  def file_loader_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    download(anvil.server.call('pull_data'))
