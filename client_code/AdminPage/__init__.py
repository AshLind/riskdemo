from ._anvil_designer import AdminPageTemplate
from anvil import *
import anvil.facebook.auth
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..Admin_JobDefEdit import Admin_JobDefEdit
from ..Admin_AggEdit import Admin_AggEdit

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
    self.JobDef_Repeating.add_event_handler('x-edit-jobdef', self.edit_jobdef_click)
    self.JobDef_Repeating.add_event_handler('x-delete-jobdef', self.delete_jobdef_click)
    self.Agg_Repeating.add_event_handler('x-edit-agg', self.edit_agg_click)
    self.Agg_Repeating.add_event_handler('x-delete-agg', self.delete_agg_click)
    pass

  def add_jobdef_click(self, **event_args):
    item = {}
    editing_form = Admin_JobDefEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      print(item)
      anvil.server.call('add_jobdef', item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def edit_jobdef_click(self, jdef, **event_args):
      #movie is the row from the Data Table
    item = dict(list(jdef))
    print(item)
    editing_jdef = Admin_JobDefEdit(item=item)
    print(item)
    #if the user clicks OK on the alert
    if alert(content=editing_jdef, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_jobdef', jdef, item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def delete_jobdef_click(self, jdef, **event_args):
    if confirm(f"Do you really want to delete the Job Definition {jdef['JobDef']}?"):
      anvil.server.call('delete_jobdef', jdef)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def add_agg_click(self, **event_args):
    item = {}
    editing_form = Admin_AggEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      print(item)
      anvil.server.call('add_agg', item)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()

  def edit_agg_click(self, agg, **event_args):
      #movie is the row from the Data Table
    item = dict(list(agg))
    print(item)
    editing_agg = Admin_AggEdit(item=item)
    print(item)
    #if the user clicks OK on the alert
    if alert(content=editing_agg, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_jobdef', agg, item)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()

  def delete_agg_click(self, agg, **event_args):
    if confirm(f"Do you really want to delete the Aggregation Group/Scheme {agg['AggregationGroup']} / {agg['AggregationScheme']}?"):
      anvil.server.call('delete_agg', agg)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()
      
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

    