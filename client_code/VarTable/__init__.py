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
# remove some modules we don't need
Tabulator.modules.remove("FrozenColumns")
# change some default options
# Tabulator.default_options["layout"] = "fitDataTable"


class VarTable(VarTableTemplate):
  def __init__(self, in_jobid, in_aggscheme, in_drill, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run before the form opens.
    try:
      # dex = (app_tables.var_graphics.search(q.all_of(JobID=in_jobid,
      #                                                                   AggScheme=in_aggscheme,
      #                                                                   Plot_Variables_4 = q.like('%VaR_Net%')),
      #                                        tables.order_by("Plot_Variables_4")))
      self.var_table.visible = True
      
      dex = app_tables.var_graphics.search(
                        tables.order_by('Plot_Variables_4'),
                        q.all_of(q.all_of(JobID=in_jobid,
                                          AggScheme=in_aggscheme),
                                 q.any_of(
                                    q.all_of(Drill_Level=q.less_than(4),
                                          Plot_Variables_4 = q.like('%VaR_Net%')),
                                    q.all_of(Drill_Level=4,
                                          Plot_Variables_4 = q.not_(q.like('%VaR_Hedge%'))))))
      
      datatab = []
      for dex in dex:
        # tmprow = []
        tmprow = dict(dex)
        
        # tmprow.append(dex['BusinessDate'])
        # tmprow.append(dex['AggScheme'])
        # tmprow.append(dex['JobID'])
        # tmprow.append(dex['Drill_Level'])
        # tmprow.append(dex['Drill_Variables'])
        # tmprow.append(dex['VaR_Pie'])
        # tmprow.append(dex['MktPosition'])
        
        datatab.append(tmprow)
   
      self.var_table.data =  datatab
  
    except anvil.server.AppOfflineError:
            Notification("App is offline", style="danger").show()

    self.var_table.columns = [
            # {"title": "Business Date", "field": "BusinessDate"},
            # {"title": "Agg Scheme", "field": "AggScheme"},
            # {"title": "Job ID", "field": "JobID"},
            {"title": "Drill Level", "field": "Drill_Level", "resizable": True, "hozAlign": "center"},
            # {"title": "Drill Variables", "field": "Drill_Variables"},
            {"title": "Cell Values", "field": "TableLabel", "resizable": True},
            {"title": "VaR", "field": "VaR_Pie", "resizable": True, "hozAlign": "right"},
            {"title": "Market Position", "field": "MktPosition", "resizable": True, "hozAlign": "right"},
            # {
            #     "title": "Date Of Birth",
            #     "field": "dob",
            #     "editor": "date",
            #     "sorter": "date",
            #     "formatter": "date",
            #     "formatter_params": {"format": "%d/%m/%Y"},
            #     "editor_params": {"format": "%d/%m/%Y"},
            # },
        ]
    self.columns_dropdown.items = [col["field"] for col in self.var_table.columns]
    
    self.var_table.options = {  
            "layout": "fitDataTable",
            # "height": 400,
            # "pagination": False,
            # "progressive_load": "scroll", # load data into the table as the user scrolls
            "resizableColumnGuide": "true",
            "selectable": "highlight", 
            "pagination_size_selector": [10, 20, 50],
            "css_class": "table-striped" # add table striped layout
#             "selectable_persistence": False,
        }


    def reset_sort_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.var_table.clear_sort()

    # filtering example
    def button_filter_click(self, **event_args):
        """This method is called when the button is clicked"""
        field = self.columns_dropdown.selected_value
        symbol = self.comparison_dropdown.selected_value
        value = self.filter_textbox.text
        print(field, symbol, value)
        self.var_table.set_filter(field, symbol, value)

    def value_box_change(self, **event_args):
        """This method is called when the text in this text box is edited"""
        self.button_filter_click()

    def reset_filter_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.var_table.clear_filter()
        self.value_box.text = ""

    