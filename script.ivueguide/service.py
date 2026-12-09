#
#      Copyright (C) 2012 Tommy Winther
#      http://tommy.winther.nu
#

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
import xbmcaddon,xbmc,xbmcvfs,os
import notification
import xbmc
import source
translatePath = xbmcvfs.translatePath
ADDONID = xbmcaddon.Addon().getAddonInfo("id")
ADDON = xbmcaddon.Addon(ADDONID) 

class Service(object):
    def __init__(self):
        self.database = source.Database()
        self.database.initialize(self.onInit)
            
    def onInit(self, success):
        if success:
            self.database.updateChannelAndProgramListCaches(self.onCachesUpdated)
        else:
            self.database.close()

    def onCachesUpdated(self):

        if ADDON.getSetting('notifications.enabled') == 'true':
            n = notification.Notification(self.database, ADDON.getAddonInfo('path'))
            n.scheduleNotifications()

        self.database.close(None)
        
skin = ADDON.getSetting('skin')
path = translatePath(os.path.join('special://home', 'addons', ADDONID, 'resources', 'skins'))

if not skin in os.listdir(path):
    ADDON.setSetting('skin','Default')

try:
    if ADDON.getSetting('cache.data.on.xbmc.startup') == 'true':
        Service()
    
except source.SourceNotConfiguredException:
    pass  # ignore
except Exception as ex:
    xbmc.log('[script.ivueguide] Uncaught exception in service.py: %s' % str(ex) , xbmc.LOGDEBUG)
    
if str(ADDON.getSetting('autostart')) == "true":
        xbmc.executebuiltin("RunAddon("+ADDONID+")")



