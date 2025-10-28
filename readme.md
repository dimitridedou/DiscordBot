# Discord Bot

Στο αρχείο **`code.py`** βάζουμε το Token από το [https://discord.com/developers/applications](https://discord.com/developers/applications).

```python
    await bot.start("TOKEN_HERE")
```

## Share Post

> Αρχείο: [sharepost.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/sharepost.py)
> 

Δημιουργούμε 3 νέα κανάλια: 

- TikTok,
- Instagram
- YouTube.

Για κάθε κανάλι δημιουργούμε ξεχωριστό webhook, το οποίο θα χρησιμοποιείται από το Discord Bot για την αποστολή μηνυμάτων.

`/sharetiktok` και `/sharepostinsta` και `/sharevideoyt`

### Τρόπος λειτουργίας

1. Ο χρήστης εκτελεί μια από τις διαθέσιμες slash commands.
2. Εμφανίζεται ένα **Modal** όπου γράφει το περιεχόμενο του μηνύματος.
3. Το bot στέλνει το μήνυμα στο αντίστοιχο κανάλι μέσω του σωστού **webhook URL**.
4. Ο χρήστης λαμβάνει **ephemeral επιβεβαίωση** (ορατή μόνο σε εκείνον).

## Αποστολή μηνυμάτων μέσω Modal στο Discord

> Αρχείο: [sharepost.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/sharepost.py)
> 

Επιτρέπει στους Admins να στέλνουν μηνύματα μέσω ενός εύχρηστου Modal παραθύρου στο Discord.

 Προσθέτει την εντολή `/sendmessage`, η οποία επιτρέπει την αποστολή μηνυμάτων από εξουσιοδοτημένους χρήστες σε κανάλια ή threads.

## Ενημέρωση Στατιστικών Server

> Αρχείο: [updateserverinsights.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/updateserverinsights.py)
> 

Το αρχείο updateserverinsights.py προσθέτει στο Discord bot μια εντολή που ενημερώνει στατιστικά στοιχεία (insights) του server, όπως το πλήθος των μελών και των ρόλων.
Η εντολή μπορεί να εκτελεστεί μόνο από χρήστες με συγκεκριμένους ρόλους, μέσω της slash command `/updateserverinsights`.

### Παράμετροι / Προσαρμογή

- `GUILD_ID` → ID του Discord server σου.
- `voice_channel_meli` → ID καναλιού φωνής όπου θα ενημερώνεται το πλήθος των μελών.
- `role_*` → IDs ρόλων για κατηγορίες χρηστών (Developer, Network, Cybersecurity κ.λπ.).
- `allowed_roles` → Λίστα ρόλων που μπορούν να χρησιμοποιήσουν την εντολή.

## Tools

- [binary2decimal.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/binary2decimal.py) ⇒ Εντολή `/binary2decimal`
- [decimal2binary.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/decimal2binary.py) ⇒ Εντολή `/decimal2binary`
- [decimal2hex.py](https://github.com/dimitridedou/DiscordBot/blob/main/cogs/decimal2hex.py) ⇒ Εντολή `/decimal2hex`
