# Privacy gate

This repo is **private** and still must stay free of: family names, contacts, phone numbers, email addresses, the identity or task names of the
private seat, Fotos - Fam media, `.bak` files, tokens and keys.

Before every commit or push run the scan with a host-local deny file that is **never committed**:

```
rg -n -i -w -f ~/.config/agents-backlog/private-terms.txt .      # exit 1 (no matches) is the pass
rg -n -E "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}" .      # emails
rg -n -E "\\(?[0-9]{3}\\)?[ .-][0-9]{3}[ .-][0-9]{4}\\b" .         # phone numbers
rg --files -g "*.bak*" -g "*.jpg" -g "*.png" -g "*.heic" -g "*.mp4" -g "*.mov" .   # backups and media
```

`_test/test_scheduler.py::Privacy` also checks every tracked file against the built-in split deny list.
