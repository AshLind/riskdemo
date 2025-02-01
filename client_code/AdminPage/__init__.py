from ._anvil_designer import AdminPageTemplate
from anvil import *
import anvil.facebook.auth
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..JobDefEdit import JobDefEdit

class AdminPage(AdminPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()

  def Button_JobDef_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.JobDef_Panel.add_component(self.JobDef_Grid)
    self.JobDef_Panel.add_component(self.Button_Add_JobDef)
    self.JobDef_Repeating.items = app_tables.job_definition.search()
    pass

  def add_jobdef_click(self, **event_args):
    item = {}
    editing_form = JobDefEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=False):
      #add the movie to the Data Table with the filled in information
      anvil.server.call('add_jobdef', item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def Button_Agg_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.Agg_Panel.add_component(self.Agg_Grid)
    self.Agg_Panel.add_component(self.Button_Add_Agg)
    self.Agg_Repeating.items = app_tables.aggregation_group.search()
    pass
    
  def Button_Pos_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.Position_Panel.add_component(self.Pos_Grid)
    self.Position_Panel.add_component(self.Button_Add_Pos)
    self.Pos_Repeating.items = app_tables.position_group.search()
    pass
    
  def Button_Price_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.Price_Panel.add_component(self.Price_Grid)
    self.Price_Panel.add_component(self.Button_Add_Price)
    self.Price_Repeating.items = app_tables.price_group.search()
    pass

    