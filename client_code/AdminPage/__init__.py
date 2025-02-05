from ._anvil_designer import AdminPageTemplate
from anvil import *
import anvil.facebook.auth
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import m3.components as m3
from ..Admin_JobDefEdit import Admin_JobDefEdit
from ..Admin_AggEdit import Admin_AggEdit
from ..Admin_PosGrpEdit import Admin_PosGrpEdit
from ..Admin_PrcGrpEdit import Admin_PrcGrpEdit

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
    self.button_jobdef.bold = "true"
    self.button_jobdef.appearance = "tonal"
    self.button_AggGroup.bold = "false"
    self.button_AggGroup.appearance = "filled"
    self.button_PosGroup.bold = "false"
    self.button_PosGroup.appearance = "filled"
    self.button_PriceGroup.bold = "false"
    self.button_PriceGroup.appearance = "filled"
    self.JobDef_Panel.add_component(self.JobDef_Grid)
    self.JobDef_Panel.add_component(self.Button_Add_JobDef)
    self.JobDef_Repeating.items = app_tables.job_definition.search()
    self.JobDef_Repeating.add_event_handler('x-edit-jobdef', self.edit_jobdef_click)
    self.JobDef_Repeating.add_event_handler('x-delete-jobdef', self.delete_jobdef_click)
    pass

  def add_jobdef_click(self, **event_args):
    item = {}
    editing_form = Admin_JobDefEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      anvil.server.call('add_jobdef', item)
      #refresh the Data Grid
      self.JobDef_Repeating.items = app_tables.job_definition.search()

  def edit_jobdef_click(self, jdef, **event_args):
      #movie is the row from the Data Table
    item = dict(list(jdef))
    editing_jdef = Admin_JobDefEdit(item=item)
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


  def Button_Agg_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.button_jobdef.bold = "false"
    self.button_jobdef.appearance = "filled"
    self.button_AggGroup.bold = "true"
    self.button_AggGroup.appearance = "tonal"
    self.button_PosGroup.bold = "false"
    self.button_PosGroup.appearance = "filled"
    self.button_PriceGroup.bold = "false"
    self.button_PriceGroup.appearance = "filled"
    self.Agg_Panel.add_component(self.Agg_Grid)
    self.Agg_Panel.add_component(self.Button_Add_Agg)
    self.Agg_Repeating.items = app_tables.aggregation_group.search()
    self.Agg_Repeating.add_event_handler('x-edit-agg', self.edit_agg_click)
    self.Agg_Repeating.add_event_handler('x-delete-agg', self.delete_agg_click)
    pass
    
  def add_agg_click(self, **event_args):
    item = {}
    editing_form = Admin_AggEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      anvil.server.call('add_agg', item)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()

  def edit_agg_click(self, agg, **event_args):
      #movie is the row from the Data Table
    item = dict(list(agg))
    editing_agg = Admin_AggEdit(item=item)
    #if the user clicks OK on the alert
    if alert(content=editing_agg, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_agg', agg, item)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()

  def delete_agg_click(self, agg, **event_args):
    if confirm(f"Do you really want to delete the Aggregation Group/Scheme {agg['AggregationGroup']} / {agg['AggregationScheme']}?"):
      anvil.server.call('delete_agg', agg)
      #refresh the Data Grid
      self.Agg_Repeating.items = app_tables.aggregation_group.search()
      
  def Button_Pos_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.button_jobdef.bold = "false"
    self.button_jobdef.appearance = "filled"
    self.button_AggGroup.bold = "false"
    self.button_AggGroup.appearance = "filled"
    self.button_PosGroup.bold = "true"
    self.button_PosGroup.appearance = "tonal"
    self.button_PriceGroup.bold = "false"
    self.button_PriceGroup.appearance = "filled"
    self.Position_Panel.add_component(self.Pos_Grid)
    self.Position_Panel.add_component(self.Button_Add_Pos)
    self.Pos_Repeating.items = app_tables.position_group.search()
    self.Pos_Repeating.add_event_handler('x-edit-posgrp', self.edit_posgrp_click)
    self.Pos_Repeating.add_event_handler('x-delete-posgrp', self.delete_posgrp_click)
    pass
    
  def add_posgrp_click(self, **event_args):
    item = {}
    editing_form = Admin_PosGrpEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      anvil.server.call('add_posgrp', item)
      #refresh the Data Grid
      self.Pos_Repeating.items = app_tables.position_group.search()

  def edit_posgrp_click(self, pos, **event_args):
      #movie is the row from the Data Table
    item = dict(list(pos))
    editing_pos = Admin_PosGrpEdit(item=item)
    #if the user clicks OK on the alert
    if alert(content=editing_pos, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_posgrp', pos, item)
      #refresh the Data Grid
      self.Pos_Repeating.items = app_tables.position_group.search()

  def delete_posgrp_click(self, pos, **event_args):
    if confirm(f"Do you really want to delete the Position Group {pos['PositionGroup']}?"):
      anvil.server.call('delete_posgrp', pos)
      #refresh the Data Grid
      self.Pos_Repeating.items = app_tables.position_group.search()


    
  def Button_Price_click(self, **event_args):
    self.JobDef_Panel.clear()
    self.Agg_Panel.clear()
    self.Position_Panel.clear()
    self.Price_Panel.clear()
    self.button_jobdef.bold = "false"
    self.button_jobdef.appearance = "filled"
    self.button_AggGroup.bold = "false"
    self.button_AggGroup.appearance = "filled"
    self.button_PosGroup.bold = "false"
    self.button_PosGroup.appearance = "filled"
    self.button_PriceGroup.bold = "true"
    self.button_PriceGroup.appearance = "tonal"
    self.Price_Panel.add_component(self.Price_Grid)
    self.Price_Panel.add_component(self.Button_Add_Price)
    self.Price_Repeating.items = app_tables.price_group.search()
    self.Price_Repeating.add_event_handler('x-edit-prcgrp', self.edit_prcgrp_click)
    self.Price_Repeating.add_event_handler('x-delete-prcgrp', self.delete_prcgrp_click)
    pass
    
  def add_prcgrp_click(self, **event_args):
    item = {}
    editing_form = Admin_PrcGrpEdit(item=item)
      #if the user clicks OK on the alert
    if alert(content=editing_form, large=True):
      #add the movie to the Data Table with the filled in information
      anvil.server.call('add_prcgrp', item)
      #refresh the Data Grid
      self.Price_Repeating.items = app_tables.price_group.search()

  def edit_prcgrp_click(self, prc, **event_args):
      #movie is the row from the Data Table
    item = dict(list(prc))
    editing_prc = Admin_PrcGrpEdit(item=item)
    #if the user clicks OK on the alert
    if alert(content=editing_prc, large=True):
      #pass in the Data Table row and the updated info
      anvil.server.call('update_prcgrp', prc, item)
      #refresh the Data Grid
      self.Price_Repeating.items = app_tables.price_group.search()

  def delete_prcgrp_click(self, prc, **event_args):
    if confirm(f"Do you really want to delete the Price Group {prc['PriceGroup']}?"):
      anvil.server.call('delete_prcgrp', prc)
      #refresh the Data Grid
      self.Price_Repeating.items = app_tables.price_group.search()
    