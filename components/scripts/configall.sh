#/bin/bash

NAME='s1381-1-300-254'

dnf --refresh -y upgrade
useradd -m diag
echo 'diag:12345678' | chpasswd
cp connection /etc/NetworkManager/system-connections/Economics.nmconnection
chown root:root /etc/NetworkManager/system-connections/Economics.nmconnection
chmod 600 /etc/NetworkManager/system-connections/Economics.nmconnection

dnf install -y veyon
veyon-cli authkeys import admin/public admin_public_key.pem
chmod 666 /etc/veyon/keys/public/admin/key
mkdir /etc/xdg/Veyon\ Solutions/
cp -rf Veyon.conf /etc/xdg/Veyon\ Solutions/Veyon.conf
chown root:root /etc/xdg/Veyon\ Solutions/Veyon.conf
chmod 644 /etc/xdg/Veyon\ Solutions/Veyon.conf

hostnamectl set-hostname $NAME

#reboot
