from ._anvil_designer import AggRowTemplateTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class AggRowTemplate(AggRowTemplateTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
        # Any code you write here will run before the form opens.
  def edit_aggrow_click(self, **event_args):
    self.parent.raise_event('x-edit-agg', agg=self.item)

  def delete_aggrow_click(self, **event_args):
    self.parent.raise_event('x-delete-agg', agg=self.item)
