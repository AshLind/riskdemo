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
    self.JobDef_Repeating.add_event_handler('x-edit-jobdef', self.edit_jobdef)
    self.JobDef_Repeating.add_event_handler('x-delete-jobdef', self.delete_jobdef)
    pass

  def add_jobdef_click(self, **event_args):
    item = {}
    editing_form = JobDefEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      print(item)
      anvil.server.call('add_jobdef', item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def edit_jobdef(self, jdef, **event_args):
      #movie is the row from the Data Table
    item = dict(jdef)
    editing_form = JobDefEdit(item=item)
  
    #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_jobdef', jdef, item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def edit_jobdef_click(self, **event_args):
    self.parent.raise_event('x-edit-jobdef', jobdef=self.item)

  def delete_jobdef(self, jdef, **event_args):
    if confirm(f"Do you really want to delete the Job Definition {jdef['JobDef']}?"):
      anvil.server.call('delete_jobdef', jdef)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def delete_jobdef_click(self, **event_args):
    self.parent.raise_event('x-delete-jobdef', jobdef=self.item)
  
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

    