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
      # print(datatab)
      
        
      # , 'AggScheme', 'JobID', 'Drill_Level', 'Drill_Variables', 'VaR_Pie', 'Mkt_Position'

    #   dex = app_tables.machines.search(tables.order_by('Product'))
    #   datatab = []

    #   machines = app_tables.machines.search(tables.order_by('Product'))
# machines_list = []

# for machine in machines:
#     inner_list = []

#     inner_list.append(machine['M1'])
#     inner_list.append(machine['M2'])
#     # etc for the other columns

    # machine_list.append(inner_list)

      # print(datatab)
      self.var_table.data =  datatab
  
    except anvil.server.AppOfflineError:
            Notification("App is offline", style="danger").show()

    self.var_table.columns = [
            # {"title": "Business Date", "field": "BusinessDate"},
            # {"title": "Agg Scheme", "field": "AggScheme"},
            # {"title": "Job ID", "field": "JobID"},
            {"title": "Drill Level", "field": "Drill_Level", "resizable": True},
            # {"title": "Drill Variables", "field": "Drill_Variables"},
            {"title": "Cell Values", "field": "TableLabel", "resizable": True, "width": 60},
            {"title": "VaR", "field": "VaR_Pie", "resizable": True},
            {"title": "Market Position", "field": "MktPosition", "resizable": True},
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

    self.var_table.options = {            
            # "resizableColumnGuide": "true",
            "selectable": "highlight", 
            "pagination_size_selector": [5, 10, 20],
            "css_class": "table-striped" # add table striped layout
#             "selectable_persistence": False,
        }


    