import folium
import pandas

data = pandas.read_csv("volcano.txt")
lat = list(data["LAT"])
lon = list(data["LON"])
type = list(data["class"].fillna("No Aplica"))
name = list(data["V_Name"])
risk = list(data["risk"].fillna("Ningun Riesgo"))

def custom_icon_by_risk(risk_level):
    if risk_level == 3 :
        return folium.CustomIcon("https://i.imgur.com/ZEuhUxZ.png", icon_size=(15,15))
    elif risk_level == 2:
        return folium.CustomIcon("https://i.imgur.com/uvxadOr", icon_size=(15,15))
    elif risk_level in [0, 1]:
        return folium.CustomIcon("https://i.imgur.com/FENFj1B", icon_size=(15,15))
    else:
        return folium.CustomIcon("https://i.imgur.com/FENFj1B", icon_size=(15,15))

html = """
<div style = font-size: 3pt;">
Volcan: <a href= "https://www.google.com/search?q=%%22%s%%22" target="_blank">%s</a><br>
Clase: %s <br>
Riesgo: %s
</div>
 """

map = folium.Map(location=[4.70537, -74.23961], zoom_start=6, tiles="CartoDB positron", attr= "© OpenStreetMap contributors, © CARTO")

fgv= folium.FeatureGroup(name="Volcanoes")

for lt, ln, ty , name, ri in zip(lat, lon, type, name, risk):
    iframe = folium.IFrame (html = html % (name, name, ty, ri ), width=175, height=70)
    icon = custom_icon_by_risk(ri)
    fgv.add_child(folium.Marker(location = [lt,ln], popup= folium.Popup(iframe), icon=icon))

fgp= folium.FeatureGroup(name="Population")

fgp.add_child(folium.GeoJson(data=open("world.json", "r", encoding="utf-8-sig").read(), style_function=lambda x: {'fillColor':'green' if x ['properties']['POP2005'] < 10000000 else 'orange' if 10000000 <= x ['properties']["POP2005"] < 20000000 else 'RED'}))

map.add_child(fgv)
map.add_child(fgp)
map.add_child(folium.LayerControl())

map.save("Map1.html")

