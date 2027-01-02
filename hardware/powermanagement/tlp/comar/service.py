# -*- coding: utf-8 -*-
from comar.service import *
import os

serviceType = "local"
serviceDesc = _({
    "en": "TLP Power Management",
    "tr": "TLP Güç Yönetimi Hizmeti"
})
serviceDefault = "on"

DAEMON = "/usr/sbin/tlp"

@synchronized
def start():
    startService(command=DAEMON,
                 args="init start",
                 donotify=True)

@synchronized
def stop():
    stopService(command=DAEMON,
                args="init stop",
                donotify=True)

def reload():
    run("%s init force-reload" % DAEMON)

def status():
    return os.path.isdir("/run/tlp")
