# 13 — Storage, Filesystems & Backup Engineering

## Storage hierarchy
CPU registers and caches are closest to the processor; RAM holds active working data; SSDs and HDDs provide persistent local storage; network and cloud storage provide remote capacity. Faster tiers generally cost more per unit and have less capacity.

## HDD, SSD and flash
- HDD: magnetic platters and moving heads; capacity-oriented and sensitive to shock while operating.
- SATA SSD: flash storage using the SATA interface.
- NVMe SSD: flash storage using PCIe/NVMe; performance depends on drive, lanes, cooling and workload.
- USB flash drives and memory cards: portable flash storage, not a substitute for a verified backup.

## Filesystems and partitions
A filesystem organizes files, directories and metadata. Common examples include NTFS, FAT32, exFAT, ext4 and APFS. Compatibility and features differ. GPT is a modern partition-table format; MBR is older and has limitations. Formatting or deleting partitions can destroy data. Verify the target and make a tested backup first.

## Integrity and checksums
A SHA-256 checksum can verify that a file matches a known digest. A matching checksum does not prove a file is safe; it proves byte-for-byte agreement with the supplied digest. Obtain checksums from a trusted independent source.

## Backup strategy
The 3-2-1 principle means three copies of important data, on two types of media, with one copy off-site or offline. Use versioning, restrict backup deletion rights and test restoration. Synchronization mirrors changes and deletions; it is not automatically a backup.

## Useful checks
Windows: Settings → System → Storage; File Explorer → This PC; Disk Management (inspect only unless trained).
Linux: lsblk -f lists block devices; df -h shows mounted filesystem space; du -sh PATH estimates directory usage.

## Recovery checklist
1. Stop writing to a drive if deletion or failure is suspected.
2. Do not install recovery tools onto the affected drive.
3. Check Trash/Recycle Bin, version history and backups.
4. Restore to a separate device and verify files.
5. For critical data, consult a qualified recovery specialist.

## Lab
Back up a test folder, calculate a SHA-256 checksum, change one file, compare checksums and restore the original.
