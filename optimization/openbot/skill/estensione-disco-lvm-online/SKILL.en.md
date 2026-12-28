---
name: "Online LVM disk extension"
description: "Extend online a partition and LVM logical volume on Linux when disk has unallocated space and filesystem can grow without reboot. Use backup GPT, growpart, pvresize and lvextend with filesystem growth, verifying VG/LV and free space before and after."
---

# Online LVM disk extension

## When to use
Linux server with full disk but unallocated space after last partition, with LVM and online-extensible filesystem. If volume group has free space skip partition; if no root/sudo access or devices not visible, stop and ask host access.

## Procedure
1. Verify context and access.
   - Run `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs`.
   - Rule: announce in one line target and action before changes, to avoid errors on shared systems.
   - Rule: confirm filesystem to grow is mounted and VG has free space; if so use `lvextend -l +100%FREE -r <LV>` and skip partition steps, because no need to touch table.
   - Rule: if `lvs` shows two lines for same LV, may be linear LV with multiple segments; verify with `lvdisplay` before calling it error.
   - Rule: if not root/sudo or `/dev/mapper` and disks not visible, do not proceed: from container you cannot modify host.
2. Backup and align GPT.
   - If disk bigger than saved table, save first: `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Then `sgdisk -e /dev/<disk>` to move GPT backup to end of disk and `partprobe /dev/<disk>` or `partx -u /dev/<disk>`.
   - Rule: do before growpart, because old GPT backup can make kernel see less space than exists.
   - Rule: if hypervisor allows, create snapshot first; local backups reduce risk but don't replace it.
3. Grow partition.
   - Use `growpart /dev/<disk> <partition-number>` for last partition adjacent to free space; verify with `lsblk` that space is truly after that partition.
   - Rule: use growth tool instead of interactive editor, safer and avoids multiple table writes.
   - Rule: if partition is not last or free space not contiguous, stop: cannot simply extend.
4. Update physical volume.
   - Run `pvresize /dev/<disk><partition>`.
   - Rule: use existing partition as PV, not whole disk, unless correctly configured; verify with `pvs`.
5. Grow logical volume and filesystem.
   - Identify LV with `lvs` or `lvdisplay` and use full path, e.g. `/dev/mapper/<vg>-<lv>` or `/dev/<vg>/<lv>`.
   - Run `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>`.
   - Rule: `-r` starts filesystem growth; use only if filesystem supports online resize. If not, extend LV then use appropriate resize command, verifying first.
   - Rule: if after `pvresize` VG has zero free space, do not force: need new disk as PV or larger virtual disk.
6. Verify result.
   - Run `df -hT <mount>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <mount>`.
   - Check filesystem and LV are larger, VG has expected space and mount stays active without reboot or service/container restart.
   - Rule: do not consider done only if `df` changes: verify also `lvs` and `vgs`.
   - Run `sgdisk -v /dev/<disk>` to check table; warning about partition not aligned to 2048 sectors doesn't block if no LUKS, but for future encryption consider realigning.

## Required result
Partition, PV, LV and filesystem extended online, mount working, no reboot. Provide before/after values, commands used, backups created and warnings on residual VG space, alignment and LV segment count.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/estensione-disco-lvm-online/SKILL.en.md