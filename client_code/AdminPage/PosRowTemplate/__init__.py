from ._anvil_designer import PosRowTemplateTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class PosRowTemplate(PosRowTemplateTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
  def edit_posgrprow_click(self, **event_args):
    self.parent.raise_event('x-edit-posgrp', agg=self.item)

  def delete_posgrprow_click(self, **event_args):
    self.parent.raise_event('x-delete-posgrp', agg=self.item)
