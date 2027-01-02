#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

import glob
from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

def build():
    autotools.make()

def install():
    autotools.rawInstall("DESTDIR=%s \
                          TLP_WITH_SYSTEMD=0 \
                          TLP_WITH_ELOGIND=1 \
                          TLP_NO_INIT=1 \
                          TLP_SBIN=/usr/sbin \
                          TLP_BIN=/usr/bin \
                          TLP_TLIB=/usr/share/tlp \
                          TLP_ULIB=/usr/lib/udev \
                          TLP_ELOD=/usr/lib/elogind/system-sleep \
                          TLP_CONFUSR=/etc/tlp.conf \
                          TLP_CONFDIR=/etc/tlp.d \
                          TLP_MAN=/usr/share/man \
                          install install-man" % get.installDIR())

    for service in glob.glob("%s/usr/share/dbus-1/system-services/*.service" % get.installDIR()):
        pisitools.dosed(service, "Exec=/bin/false", "Exec=/usr/sbin/tlp-pd")
        pisitools.dosed(service, "SystemdService=.*", "")

    pisitools.dodoc("LICENSE", "README.rst", "changelog")