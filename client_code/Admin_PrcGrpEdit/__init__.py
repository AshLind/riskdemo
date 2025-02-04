from ._anvil_designer import Admin_PrcGrpEditTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class Admin_PrcGrpEdit(Admin_PrcGrpEditTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    alist = list(
      set([(r["AggregationGroup"]) for r in app_tables.aggregation_group.search()])
    )
    self.AggScheme_input.items = alist
    plist = list(
      set([(r["PositionGroup"]) for r in app_tables.position_group.search()])
    )
    self.posgrp_input.items = plist
    clist = list(set([(r["PriceGroup"]) for r in app_tables.price_group.search()]))
    self.pricegrp_input.items = clist
