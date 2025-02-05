from ._anvil_designer import VarDetailTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..singlepie import singlepie
from ..barplots import barplots
from ..VarTable import VarTable


class VarDetail(VarDetailTemplate):
  def __init__(self, jobid, aggscheme, drill_level, detailtype, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.flow_panel_pie_det.clear()
    self.column_panel_bar_det.clear()
    self.column_panel_table_det.clear()
    # Any code you write here will run before the form opens.
    if detailtype == 'Pie':
      for i in range(1, 25):
          self.flow_panel_pie_det.add_component(singlepie(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level, in_pie=i))
    elif detailtype == 'Bar':
      self.column_panel_bar_det.add_component(barplots(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
    elif detailtype == 'Table':
      self.column_panel_table_det.add_component(VarTable(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
