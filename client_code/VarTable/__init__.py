from ._anvil_designer import VarTableTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.js

from tabulator.Tabulator import Tabulator

class VarTable(VarTableTemplate):
  def __init__(self, in_jobid, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
