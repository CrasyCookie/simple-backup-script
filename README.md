# Backup scripts

`backup-timer.py` simply backs up a file or directory to another, and
is meant to be used periodically such as on a systemd timer. It will
create a structure as such:
```
destination/
destination/{timeframe}/{ISO 8601 time}
```
Wherein `destination` is the one specified in the commandline, and
`ISO 8601 time` is the backed-up file/directory.

## Licence

GPLv2 or later
