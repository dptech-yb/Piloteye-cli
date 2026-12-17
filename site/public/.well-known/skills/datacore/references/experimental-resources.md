# Experimental resources

## Bookings

```bash
piloteye-data --json booking list
piloteye-data --json booking qualified --station STATION --material-state liquid|solid
piloteye-data --json booking show BOOKING_ID
piloteye-data booking create --file booking.json --yes
piloteye-data booking update BOOKING_ID --file patch.json --yes
piloteye-data booking cancel BOOKING_ID --yes
```

The scheduler remains authoritative for station type, operator qualifications, lifecycle rules, and conflicts. Solid-state station rules and liquid-state qualification rules are not reimplemented in the Skill.

## Reagents and chemicals

```bash
piloteye-data --json chemical search "LiPF6"
piloteye-data --json chemical resolve "LiPF6" "EC"
piloteye-data --json reagent inventory --q EC
piloteye-data --json reagent tasks --status pending
piloteye-data --json reagent task RECIPE_ID
```

Reagent writes use JSON plus `--yes`: `create-task`, `assign`, and `status`. `confirm` also requires `--yes`. Inventory and task visibility continues to follow reagent group roles.

## Data tools

`piloteye-data --json tool history --limit 50` lists the signed-in user's archived tool runs. It does not expose another user's input or output. Tool execution is introduced capability by capability; use `piloteye-data capabilities` rather than guessing an internal endpoint.
