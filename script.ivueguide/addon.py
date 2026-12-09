#
#      Copyright (C) 2012 Tommy Winther
#      http://tommy.winther.nu

#  This Program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2, or (at your option)
#  any later version.
#
#  This Program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this Program; see the file LICENSE.txt.  If not, write to
#  the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.
#  http://www.gnu.org/copyleft/gpl.html
#

import xbmc,xbmcvfs,xbmcgui,xbmcaddon,os,shutil
import urllib.request

translatePath = xbmcvfs.translatePath

ADDONID =xbmcaddon.Addon().getAddonInfo("id")
ADDON = xbmcaddon.Addon(ADDONID) 

skin = ADDON.getSetting('skin')
path = translatePath(os.path.join('special://home', 'addons', ADDONID, 'resources', 'skins'))
if not skin in os.listdir(path):
    ADDON.setSetting('skin','Default')

savepath = translatePath(os.path.join('special://profile', 'addon_data', ADDONID))
iniFile = translatePath(os.path.join('special://profile', 'addon_data', ADDONID, 'addons.ini'))
ivueINI = 'https://raw.githubusercontent.com/totaltec2014/ivue4/refs/heads/main/script.ivueguide/addons.ini'

d = xbmcgui.Dialog()

try:
    os.stat(savepath)
except:
    os.makedirs(savepath)
    
    
try:
    req = urllib.request.Request(ivueINI, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=15) as response:
        data = response.read()
        
    # Write directly using xbmcvfs (supports special:// and network paths)
    with xbmcvfs.File(iniFile, 'wb') as f:
        f.write(data)
    
except Exception as e:
    xbmc.log(f'Download failed for addons.ini: {str(e)}', xbmc.LOGERROR)


import gui
try:
	w = gui.TVGuide()
	w.doModal()
	del w
except Exception as e:
		d.ok(ADDONID, str(e))
