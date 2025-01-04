from ._anvil_designer import VaRResultsPageTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables.query as q
from anvil.tables import app_tables
from ..singlepie import singlepie
from ..barplots import barplots

import plotly.graph_objects as go


class VaRResultsPage(VaRResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Initialize Pulldowns
    jlist = list(set([(r['JobID']) for r in app_tables.var_structure.search()]))
    self.Select_JobID.items = jlist
    alist = list(set([(r['AggScheme']) for r in app_tables.var_structure.search()]))
    self.Select_AggScheme.items = alist
    self.Select_DisplayType.items = ['Pie', 'Bar', 'Table']
    # maxdrill = app_tables.var_structure.search(tables.order_by('Drill_Level', ascending=False))
    maxdrill = list(set([(r['Drill_Level']) for r in app_tables.var_structure.search(tables.order_by('Drill_Level', ascending=False))]))[0]
    # df = app_tables.my_datatable.search(tables.order_by('row'), Project= project)
    print(maxdrill)
    self.Slider_AggLevel.max = maxdrill - 1

    # [r['JobID'] for r in app_tables.var_structure.search(q.all_of())] 
    
    # ids, parents, labels, text = anvil.server.call('get_StructureData')
      # StructureDF = StructureDF[(StructureDF["JobID"] == 'DailyVaR_19941019') & 
      #                           (StructureDF["BusinessDate"] == 19941019) &
      #                           (StructureDF["AggScheme"]=='RegionBookStratCrv')]
      # ids = StructureDF['Ucell'].to_list()
      # parents = StructureDF['Uparent'].to_list()
      # labels = StructureDF['Cell'].to_list()
      # text = StructureDF['Structure_Label'].to_list()
   
    pass

  def Button_Refresh_click(self, **event_args):
    jobid =  self.Select_JobID.selected_value
    aggscheme = self.Select_AggScheme.selected_value
    drill_level = self.Slider_AggLevel.value
    # Will Allow Business date to be entered to limit choices on JobID's   - BusinessDate='19941019',
    ids = [r['Ucell'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]           
    labels = [r['Cell'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    parents = [r['Uparent'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    text = [r['Structure_Label'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    fig=go.Figure(go.Sunburst(
    ids=ids,
    labels=labels,
    parents=parents,
    text=text,    
    maxdepth=-1))
    
    fig.update_layout(margin = dict(t=0, l=0, r=0, b=0))
    self.VaR_Structure.figure = fig
    self.flow_panel_pie.clear()
    self.column_panel_bar.clear()
    self.column_panel_table.clear()
    if self.Select_DisplayType.selected_value == 'Pie':
      for i in range(1, 25):
      # print('Calling Subplot')
      # print(i)
          self.flow_panel_pie.add_component(singlepie(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level, in_pie=i))
    elif self.Select_DisplayType.selected_value == 'Bar':
      self.column_panel_bar.add_component(barplots(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
    elif self.Select_DisplayType.selected_value == 'Table':
      self.column_panel_table.add_component(barplots(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
    pass
    

  def Slider_AggLevel_change(self, **event_args):
    """This method is called when the value of the component is changed"""
   # items = app_tables.plants.search()
    self.flow_panel_1.clear()
    for i in range(1,5):
      self.flow_panel_1.add_component(singlepie(in_jobid='DailyVaR_19941019', in_aggscheme='RegionBookStratCrv', in_drill=4))
      # print(i)
    pass
  
  
  # def outlined_button_1_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig', 2007)  
  #   self.plot_1.figure = fig
  #   pass

  # def outlined_button_2_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig',2002)  
  #   self.plot_1.figure = fig
  #   pass

  # def outlined_button_3_click(self, **event_args):
  #   """This method is called when the button is clicked"""
  #   fig, sunfig = anvil.server.call('create_fig', 1952)  
  #   self.plot_1.figure = sunfig
  #   pass

      