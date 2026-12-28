---
name: Online-Erweiterung eines LVM-Diskes
description: Erweitert online eine Partition und ein LVM-Logisches Volume unter
  Linux, wenn der Disk unzugewiesenen Speicher hat und das Dateisystem ohne
  Neustart wachsen kann. Nutzt GPT-Backup, growpart, pvresize und lvextend mit
  Dateisystem-Erweiterung und prüft VG/LV und freien Speicher vorher und nachher.
---

# Online-Erweiterung eines LVM-Diskes

## Wann man sie nutzt
Linux-Server mit vollem Disk, aber unzugewiesenem Speicher nach der letzten Partition, mit LVM und online erweiterbarem Dateisystem. Wenn die Volume Group freien Speicher hat, überspringe die Partition; wenn du keinen root/sudo-Zugriff hast oder die Geräte nicht sichtbar sind, halt an und bitte um Zugriff auf den Host.

## Verfahren
1. Prüfe Kontext und Zugriff.
   - Führe `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs` aus.
   - Regel: melde in einer Zeile Ziel und Aktion vor den Änderungen, weil das auf geteilten Systemen Fehler vermeidet.
   - Regel: bestätige, dass das zu vergrößernde Dateisystem gemountet ist und die VG freien Speicher hat; wenn sie ihn hat, nutze `lvextend -l +100%FREE -r <LV>` und überspringe die Partitionsschritte, weil die Tabelle nicht angefasst werden muss.
   - Regel: wenn `lvs` zwei Zeilen für dasselbe LV zeigt, kann es ein lineares LV mit mehreren Segmenten sein; prüfe mit `lvdisplay`, bevor du es als Fehler bezeichnest.
   - Regel: wenn du nicht root/sudo bist oder `/dev/mapper` und die Disks nicht sichtbar sind, fahre nicht fort: aus einem Container kannst du den Host nicht ändern.
2. GPT-Backup und Ausrichtung.
   - Wenn der Disk größer ist als die gespeicherte Tabelle, speichere zuerst: `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Dann `sgdisk -e /dev/<disk>`, um das GPT-Backup ans Disk-Ende zu verschieben, und `partprobe /dev/<disk>` oder `partx -u /dev/<disk>`.
   - Regel: mach das vor growpart, denn ein altes GPT-Backup kann dem Kernel weniger Speicher vortäuschen als tatsächlich vorhanden ist.
   - Regel: wenn der Hypervisor es zulässt, erstelle vorher einen Snapshot; lokale Backups senken das Risiko, ersetzen es aber nicht.
3. Lass die Partition wachsen.
   - Nutze `growpart /dev/<disk> <numero-partizione>` für die letzte Partition, die an den freien Speicher angrenzt; prüfe mit `lsblk`, dass der Speicher wirklich hinter dieser Partition liegt.
   - Regel: nutze das Erweiterungswerkzeug statt eines interaktiven Editors, weil es sicherer ist und mehrfaches Schreiben der Tabelle vermeidet.
   - Regel: wenn die Partition nicht die letzte ist oder der freie Speicher nicht zusammenhängend ist, halt an: eine einfache Erweiterung ist nicht möglich.
4. Aktualisiere das physische Volume.
   - Führe `pvresize /dev/<disk><partizione>` aus.
   - Regel: nutze die existente Partition als PV, nicht den ganzen Disk, außer bei korrekter Konfiguration; prüfe mit `pvs`.
5. Lass das logische Volume und das Dateisystem wachsen.
   - Identifiziere das LV mit `lvs` oder `lvdisplay` und nutze den vollen Pfad, zum Beispiel `/dev/mapper/<vg>-<lv>` oder `/dev/<vg>/<lv>`.
   - Führe `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>` aus.
   - Regel: `-r` startet die Erweiterung des Dateisystems; nutze es nur, wenn das Dateisystem Online-Resize unterstützt. Wenn nicht, erstrecke das LV zuerst und nutze dann den zum Dateisystem passenden Resize-Befehl, prüfe ihn vorher.
   - Regel: wenn die VG nach `pvresize` null freien Speicher hat, erzwinge nicht: es braucht einen neuen Disk als PV oder einen größeren virtuellen Disk.
6. Prüfe das Ergebnis.
   - Führe `df -hT <montatura>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <montatura>` aus.
   - Prüfe, dass Dateisystem und LV größer sind, dass die VG den erwarteten Speicher hat und dass der Mountpoint ohne Neustart oder Restart von Diensten/Containern aktiv bleibt.
   - Regel: betrachte die Arbeit nicht als erledigt, nur weil `df` sich ändert: prüfe auch `lvs` und `vgs`.
   - Führe `sgdisk -v /dev/<disk>` aus, um die Tabelle zu kontrollieren; eine Warnung über eine nicht auf 2048 Sektoren ausgerichtete Partition blockiert nicht, wenn kein LUKS vorhanden ist, aber für künftige Verschlüsselung lohnt sich eine neue Ausrichtung.

## Gewünschtes Ergebnis
Partition, PV, LV und Dateisystem online erweitert, funktionierender Mountpoint, kein Neustart. Gib Werte vorher/nachher, genutzte Befehle, erstellte Backups und Hinweise zu verbleibendem VG-Speicher, Ausrichtung und Anzahl der LV-Segmente.
