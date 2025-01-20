from ._anvil_designer import VaRResultsPageTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables.query as q
from anvil.tables import app_tables
from ..singlepie import singlepie
from ..barplots import barplots
from ..VarTable import VarTable
from ..VarDetail import VarDetail

import plotly.graph_objects as go


class VaRResultsPage(VaRResultsPageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Initialize Pulldowns
    jlist = list(set([(r['JobID']) for r in app_tables.var_structure.search()]))
    print(jlist)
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
    vratio = [r['VaR_Ratio'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    posval = [r['MktPosition'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    varval = [r['VaR_Bar'] for r in app_tables.var_structure.search(q.all_of(JobID=jobid,
                                                                        AggScheme=aggscheme))]
    
    mer = tuple(zip(posval, varval, vratio))
    
    fig=go.Figure(go.Sunburst(
      ids=ids,
      labels=labels,
      parents=parents,
      text=text,  
      customdata=mer,
      # colorbar=dict(
      #   title=dict(
      #       text="Surface Heat",
      #       side="top",
      #       )
      #   ),
      marker=dict(
        color=varval,
        colorscale='RdBu'),
      hovertemplate='<b>%{label} </b> <br> Position: %{customdata[0]}<br> VaR: %{customdata[1]} <br> VaR_Ratio: %{customdata[2]}',
      name='',
      maxdepth=-1))
    fig.update_layout(title=dict(text=f"Aggregation Scheme: <b>{aggscheme}</b>"),  
                      margin = dict(t=30, l=0, r=0, b=0))

    
    self.VaR_Structure.figure = fig
    # self.flow_panel_pie.clear()
    # self.column_panel_bar.clear()
    # self.column_panel_table.clear()
    
    # if self.Select_DisplayType.selected_value == 'Pie':
    #   for i in range(1, 25):
    #       self.flow_panel_pie.add_component(singlepie(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level, in_pie=i))
    # elif self.Select_DisplayType.selected_value == 'Bar':
    #   self.column_panel_bar.add_component(barplots(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
    # elif self.Select_DisplayType.selected_value == 'Table':
    #   self.column_panel_table.add_component(VarTable(in_jobid=jobid, in_aggscheme=aggscheme, in_drill=drill_level))
    pass
    
  def VaRDetailButton_click(self, **event_args):
    """This method is called when the link is clicked"""
    #pass in an empty dictionary to VarDetail
    jobid =  self.Select_JobID.selected_value
    aggscheme = self.Select_AggScheme.selected_value
    drill_level = self.Slider_AggLevel.value
    detailtype=self.Select_DisplayType.selected_value
    # self.flow_panel_pie_det.clear()
    # self.column_panel_bar_det.clear()
    # self.column_panel_table_det.clear()
    alert(
      content=VarDetail(jobid, aggscheme, drill_level, detailtype),
      title="VaR Results Detail",
      large=True,
    )