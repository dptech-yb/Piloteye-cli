# Projects and experiments

Use read commands first:

```bash
piloteye-data --json project list
piloteye-data --json project show PROJECT_ID
piloteye-data --json project lineage PROJECT_ID
piloteye-data --json experiment list
piloteye-data --json experiment show EXPERIMENT_ID
piloteye-data --json experiment lineage EXPERIMENT_ID
```

Lists and records are already filtered by the signed-in user's project role and trial-account policy. A not-found response may intentionally hide a resource the user cannot access; do not probe around it.

Creating or updating records uses a reviewed JSON payload and explicit confirmation:

```bash
piloteye-data project create --file project.json --yes
piloteye-data project update PROJECT_ID --file patch.json --yes
piloteye-data experiment create TASK_ID --file experiment.json --yes
piloteye-data experiment update EXPERIMENT_ID --file patch.json --yes
```

Do not delete records through the CLI. Destructive lifecycle administration remains in the Piloteye Data web interface.
