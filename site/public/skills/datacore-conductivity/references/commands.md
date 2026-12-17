# Conductivity commands

Discover the user's selection before operating a round:

```text
piloteye-data --json project list
piloteye-data --json experiment list --project-id 17
piloteye-data --json conductivity list 48
```

Use the selected round's `pageUrl` from `conductivity list` for subsequent commands. The URL's internal selection parameters are machine-managed and must not be shown as choices or requested from the user.

```text
piloteye-data --json conductivity status "<轮次页面链接>"
piloteye-data --json conductivity recommend "<轮次页面链接>" --yes [--wait]
piloteye-data --json conductivity export "<轮次页面链接>" --format unilab --output task.xls
piloteye-data --json conductivity export "<轮次页面链接>" --format xlsx --output weighing.xlsx
piloteye-data --json conductivity export "<轮次页面链接>" --format demo --output demo.csv
piloteye-data --json conductivity validate "<轮次页面链接>" measured.csv
piloteye-data --json conductivity upload "<轮次页面链接>" measured.csv --yes
piloteye-data --json conductivity train "<轮次页面链接>" --yes [--wait]
piloteye-data --json conductivity retry-fold "<轮次页面链接>" --fold 3 --yes
piloteye-data --json conductivity compare "<轮次页面链接>"
piloteye-data --json conductivity decide "<轮次页面链接>" continue --reason "继续优化" --yes
piloteye-data --json conductivity next "<轮次页面链接>" --yes
```

`validate` never submits. `upload` validates again server-side. `train` evaluates, merges training data, creates frozen splits, and submits five-fold work. `next` reuses the chain tail's frozen configuration rather than accepting regenerated experiment parameters.
