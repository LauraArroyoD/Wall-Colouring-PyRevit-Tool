from Autodesk.Revit.DB import*
import random

doc=__revit__.ActiveUIDocument.Document
active_view=__revit__.ActiveUIDocument.ActiveView

walls_i=FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Walls).WhereElementIsNotElementType().ToElements()
wall_types=FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_Walls).WhereElementIsElementType().ToElements()


#Let's create as many colours as types exist in our model
palette = [
    Color(31, 119, 180),   # Blue
    Color(255, 127, 14),   # Orange
    Color(44, 160, 44),    # Green
    Color(214, 39, 40),    # Red
    Color(148, 103, 189),  # Purple
    Color(140, 86, 75),    # Brown
    Color(227, 119, 194),  # Pink
    Color(127, 127, 127),  # Gray
    Color(188, 189, 34),   # Olive
    Color(23, 190, 207),   # Teal
    Color(255, 187, 120),  # Light Orange
    Color(174, 199, 232),  # Light Blue
    Color(152, 223, 138),  # Light Green
    Color(255, 152, 150),  # Light Red
    Color(197, 176, 213),  # Light Purple
    Color(196, 156, 148),  # Light Brown
    Color(247, 182, 210),  # Light Pink
    Color(199, 199, 199),  # Light Gray
    Color(219, 219, 141),  # Light Olive
    Color(158, 218, 229)   # Light Teal
]

color_map={}
palette_size = len(palette)

t=Transaction(doc, "Override Graphics") 
t.Start() 

fill_list=FilteredElementCollector(doc).OfClass(FillPatternElement).ToElements()

for pattern in fill_list: 
	if pattern.GetFillPattern().IsSolidFill: 
		solid_fill_pattern_id=pattern.Id

for wall in walls_i: 
	w_type=wall.WallType
	
	#check if we have already assigned a colour. Make it cyclical if necessary 
	if w_type.Id not in color_map: 
		assigned_color=palette[len(color_map)%palette_size]
		color_map[w_type.Id]=assigned_color 
	
	else: 
		assigned_color=color_map[w_type.Id]
		
	#Override graphics 
	og=OverrideGraphicSettings() 
	og.SetCutForegroundPatternColor(assigned_color) 
	og.SetCutForegroundPatternId(solid_fill_pattern_id) 
	
	#apply override to wall 
	active_view.SetElementOverrides(wall.Id, og) 
	print("override done successfully")
			
t.Commit()